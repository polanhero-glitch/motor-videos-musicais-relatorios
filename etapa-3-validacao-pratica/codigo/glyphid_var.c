// Etapa 3 (vertical slice): derivado literal de glyphid.c (complemento glyph-ID do
// Experimento 2) + coordenadas variaveis de hb_var.c (apply_coords: mesmas coords em
// FT_Set_Var_Design_Coordinates e hb_font_set_variations; eixo nao citado = default fvar).
// Adaptacao: campo coords ("-" ou "tag=val,...") nos modos shape e bitmaps; cache de
// faces por (font,size,coords).
// Modos (batch, TSV stdin, JSONL stdout; exit != 0 se qualquer linha falhar):
//  shape:   id \t font \t size_px \t features(csv|-) \t cluster_level \t coords(-|tag=val,...) \t texto_utf8
//           -> glyph IDs/clusters/advances/offsets do run completo (HarfBuzz, scale=size*64, 1/64px)
//  bitmaps: key \t font \t size_px \t glyph_id \t frac_x_64 \t frac_y_64 \t variant \t coords \t out_pgm
//           variant: nohint|hint  (frac = parte fracionaria da origem, 0..63 em 1/64px;
//           outline traduzido por frac antes de FT_Render_Glyph; PGM = cobertura alfa 0..255)
//  render:  id \t font \t size_px \t W \t H \t ox \t oy_baseline \t variant \t out_pgm \t glyphspec
//           glyphspec: gid,abs_x_64,abs_y_64,alpha_milli separados por ';'
//           composicao sequencial alpha-over em float: cov = 1-(1-cov)(1-a*alpha); quantiza rint(255*cov)
// Nenhum modo re-shapeia substring: bitmap/render recebem apenas glyph IDs + posicoes.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <hb.h>
#include <hb-ft.h>
#include <hb-ot.h>
#include <ft2build.h>
#include FT_FREETYPE_H
#include FT_OUTLINE_H
#include FT_MULTIPLE_MASTERS_H

static FT_Library FT;
static void esc(const char*s){for(;*s;s++){unsigned char c=*s;
  if(c=='"'||c=='\\')printf("\\%c",c); else if(c<0x20)printf("\\u%04x",c); else putchar(c);}}
static int split(char*line,char**f,int maxf){int nf=0;f[nf++]=line;
  for(char*q=line;*q&&nf<maxf;q++)if(*q=='\t'){*q=0;f[nf++]=q+1;}return nf;}

// --- coordenadas variaveis (de hb_var.c, Frente D/E6 do Exp2) ---
typedef struct{char tag[5];float val;} Coord;
static int parse_coords(const char*s,Coord*out,int max){
 if(!s||!strcmp(s,"-")||!*s)return 0;
 char tmp[1024];strncpy(tmp,s,1023);tmp[1023]=0;int n=0;
 for(char*t=strtok(tmp,",");t&&n<max;t=strtok(NULL,",")){
   char*eq=strchr(t,'=');if(!eq)continue;*eq=0;
   memset(out[n].tag,0,5);strncpy(out[n].tag,t,4);out[n].val=strtof(eq+1,NULL);n++;
 }
 return n;
}
static void axis_tag(FT_MM_Var*mm,int i,char tag[5]){
 tag[0]=(mm->axis[i].tag>>24)&0xff;tag[1]=(mm->axis[i].tag>>16)&0xff;
 tag[2]=(mm->axis[i].tag>>8)&0xff;tag[3]=mm->axis[i].tag&0xff;tag[4]=0;
}
// coords completas: eixo nao citado = default fvar. do_ft/do_hb independentes.
static int apply_coords(FT_Face face,hb_font_t*font,Coord*cs,int ncs,int do_ft,int do_hb){
 FT_MM_Var*mm=NULL; if(FT_Get_MM_Var(face,&mm))return -1;
 int na=mm->num_axis;
 FT_Fixed*ftc=malloc(sizeof(FT_Fixed)*na);
 hb_variation_t*hbv=malloc(sizeof(hb_variation_t)*na);
 for(int i=0;i<na;i++){
   char tag[5];axis_tag(mm,i,tag);
   double v=mm->axis[i].def/65536.0;
   for(int j=0;j<ncs;j++)if(!strcmp(cs[j].tag,tag))v=cs[j].val;
   ftc[i]=(FT_Fixed)llround(v*65536.0);
   hbv[i].tag=HB_TAG(tag[0],tag[1],tag[2],tag[3]);hbv[i].value=(float)v;
 }
 int e1=0; if(do_ft)e1=FT_Set_Var_Design_Coordinates(face,na,ftc);
 if(do_hb&&font)hb_font_set_variations(font,hbv,na);
 free(ftc);free(hbv);FT_Done_MM_Var(FT,mm);
 return e1?-2:na;
}
// cache de faces (font+size+coords); coords aplicadas na criacao (FT)
typedef struct{char path[1024];char coords[256];int size;FT_Face face;} FaceEnt;
static FaceEnt faces[64]; static int nfaces=0;
static FT_Face get_face(const char*path,int size,const char*coords){
  if(!coords)coords="-";
  for(int i=0;i<nfaces;i++)if(faces[i].size==size&&!strcmp(faces[i].path,path)&&!strcmp(faces[i].coords,coords))return faces[i].face;
  FT_Face face; if(FT_New_Face(FT,path,0,&face))return NULL;
  FT_Set_Pixel_Sizes(face,0,size);
  Coord cs[16];int ncs=parse_coords(coords,cs,16);
  if(ncs>0&&apply_coords(face,NULL,cs,ncs,1,0)<0)return NULL;
  if(nfaces<64){strncpy(faces[nfaces].path,path,1023);strncpy(faces[nfaces].coords,coords,255);faces[nfaces].size=size;faces[nfaces].face=face;nfaces++;}
  return face;
}

static int mode_shape(void){
  int errors=0; char*line=NULL; size_t cap=0; ssize_t n;
  while((n=getline(&line,&cap,stdin))>0){
    while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
    if(!n)continue;
    char*f[7]; int nf=split(line,f,7);
    if(nf<7){fprintf(stderr,"shape linha invalida nf=%d\n",nf);errors++;continue;}
    const char*id=f[0],*fontpath=f[1]; int size=atoi(f[2]); const char*feats=f[3];
    int cl=atoi(f[4]); const char*coords=f[5]; const char*text=f[6];
    FT_Face face=get_face(fontpath,size,coords);
    if(!face){printf("{\"id\":\"");esc(id);printf("\",\"error\":\"FT_New_Face\"}\n");errors++;continue;}
    hb_font_t*font=hb_ft_font_create(face,NULL);
    hb_font_set_scale(font,size*64,size*64);
    {Coord cs[16];int ncs=parse_coords(coords,cs,16);
     if(ncs>0)apply_coords(face,font,cs,ncs,0,1);} // HB com as mesmas coords do FT
    hb_buffer_t*buf=hb_buffer_create();
    hb_buffer_set_cluster_level(buf,(hb_buffer_cluster_level_t)cl);
    hb_buffer_add_utf8(buf,text,-1,0,-1);
    hb_buffer_set_direction(buf,HB_DIRECTION_LTR);
    hb_buffer_set_script(buf,HB_SCRIPT_LATIN);
    hb_buffer_set_language(buf,hb_language_from_string("pt",2));
    hb_feature_t fv[16]; int nfv=0;
    if(strcmp(feats,"-")){char tmp[256];strncpy(tmp,feats,255);tmp[255]=0;
      for(char*t=strtok(tmp,",");t&&nfv<16;t=strtok(NULL,","))if(hb_feature_from_string(t,-1,&fv[nfv]))nfv++;}
    hb_shape(font,buf,fv,nfv);
    unsigned ng; hb_glyph_info_t*info=hb_buffer_get_glyph_infos(buf,&ng);
    hb_glyph_position_t*pos=hb_buffer_get_glyph_positions(buf,&ng);
    long total=0; for(unsigned i=0;i<ng;i++)total+=pos[i].x_advance;
    // coordenadas variaveis FT (readback; default se nao aplicadas)
    char coords_rb[256]=""; FT_MM_Var*mm=NULL;
    if(!FT_Get_MM_Var(face,&mm)&&mm->num_axis){
      FT_Fixed*ftc=malloc(sizeof(FT_Fixed)*mm->num_axis);
      if(!FT_Get_Var_Design_Coordinates(face,mm->num_axis,ftc)){
        size_t off=0;
        for(unsigned i=0;i<mm->num_axis;i++){char tag[5];
          tag[0]=(mm->axis[i].tag>>24)&0xff;tag[1]=(mm->axis[i].tag>>16)&0xff;
          tag[2]=(mm->axis[i].tag>>8)&0xff;tag[3]=mm->axis[i].tag&0xff;tag[4]=0;
          off+=snprintf(coords_rb+off,sizeof(coords_rb)-off,"%s%s=%.2f",i?",":"",tag,ftc[i]/65536.0);}
      }
      free(ftc); FT_Done_MM_Var(FT,mm);
    }
    printf("{\"id\":\"");esc(id);printf("\",\"font\":\"");esc(fontpath);
    printf("\",\"family\":\"");esc(face->family_name?face->family_name:"");
    printf("\",\"style\":\"");esc(face->style_name?face->style_name:"");
    printf("\",\"size_px\":%d,\"features\":\"%s\",\"cluster_level\":%d,\"scale\":%d,\"unit\":\"1/64px\","
           "\"upem\":%d,\"has_fvar\":%s,\"ft_var_coords\":\"%s\",\"ft_ascender_26_6\":%ld,\"ft_descender_26_6\":%ld,"
           "\"ft_height_26_6\":%ld,\"hb_version\":\"%s\",\"ft_version\":\"%d.%d.%d\","
           "\"total_x_advance_64\":%ld,\"glyphs\":[",
      size,feats,cl,size*64,face->units_per_EM,
      hb_ot_var_has_data(hb_font_get_face(font))?"true":"false",coords_rb,
      (long)face->size->metrics.ascender,(long)face->size->metrics.descender,
      (long)face->size->metrics.height,hb_version_string(),
      FREETYPE_MAJOR,FREETYPE_MINOR,FREETYPE_PATCH,total);
    long ax=0,ay=0;
    for(unsigned i=0;i<ng;i++){
      char gname[64]=""; hb_font_get_glyph_name(font,info[i].codepoint,gname,sizeof gname);
      unsigned flags=hb_glyph_info_get_glyph_flags(&info[i]);
      printf("%s{\"visual_index\":%u,\"glyph_id\":%u,\"glyph_name\":\"",i?",":"",i,info[i].codepoint);
      esc(gname);
      printf("\",\"cluster_byte\":%u,\"x_advance_64\":%d,\"y_advance_64\":%d,\"x_offset_64\":%d,\"y_offset_64\":%d,"
             "\"abs_x_64\":%ld,\"abs_y_64\":%ld,\"unsafe_to_break\":%s}",
        info[i].cluster,pos[i].x_advance,pos[i].y_advance,pos[i].x_offset,pos[i].y_offset,
        ax+pos[i].x_offset,ay+pos[i].y_offset,(flags&HB_GLYPH_FLAG_UNSAFE_TO_BREAK)?"true":"false");
      ax+=pos[i].x_advance; ay+=pos[i].y_advance;
    }
    printf("]}\n"); fflush(stdout);
    hb_buffer_destroy(buf); hb_font_destroy(font);
  }
  return errors?1:0;
}

// rasteriza 1 glyph ID; origem fracionaria (fx,fy em 1/64px, fy p/ cima positivo como y_offset HB)
// devolve bitmap via malloc (cobertura), left/top relativos a origem inteira truncada (floor)
static int raster_glyph(FT_Face face,unsigned gid,int fx,int fy,const char*variant,
                        unsigned char**out,int*w,int*h,int*left,int*top,long*adv64){
  FT_Int32 flags=!strcmp(variant,"hint")?FT_LOAD_DEFAULT:FT_LOAD_NO_HINTING;
  if(FT_Load_Glyph(face,gid,flags))return -1;
  *adv64=face->glyph->advance.x;
  if(face->glyph->format==FT_GLYPH_FORMAT_OUTLINE&&(fx||fy))
    FT_Outline_Translate(&face->glyph->outline,fx,fy);
  if(FT_Render_Glyph(face->glyph,FT_RENDER_MODE_NORMAL))return -2;
  FT_Bitmap*b=&face->glyph->bitmap;
  *w=b->width; *h=b->rows; *left=face->glyph->bitmap_left; *top=face->glyph->bitmap_top;
  *out=malloc((size_t)(*w)*(*h)>0?(size_t)(*w)*(*h):1);
  for(int r=0;r<*h;r++)for(int c=0;c<*w;c++)
    (*out)[r*(*w)+c]=b->buffer[r*abs(b->pitch)+c];
  return 0;
}
static int write_pgm(const char*path,const unsigned char*img,int W,int H){
  FILE*f=fopen(path,"wb"); if(!f)return -1;
  fprintf(f,"P5\n%d %d\n255\n",W,H); fwrite(img,1,(size_t)W*H,f); fclose(f); return 0;
}

static int mode_bitmaps(void){
  int errors=0; char*line=NULL; size_t cap=0; ssize_t n;
  while((n=getline(&line,&cap,stdin))>0){
    while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
    if(!n)continue;
    char*f[9]; int nf=split(line,f,9);
    if(nf<9){fprintf(stderr,"bitmaps linha invalida nf=%d\n",nf);errors++;continue;}
    const char*key=f[0],*fontpath=f[1]; int size=atoi(f[2]); unsigned gid=strtoul(f[3],NULL,10);
    int fx=atoi(f[4]),fy=atoi(f[5]); const char*variant=f[6],*coords=f[7],*out=f[8];
    FT_Face face=get_face(fontpath,size,coords);
    unsigned char*bmp=NULL; int w=0,h=0,left=0,top=0; long adv=0;
    if(!face||raster_glyph(face,gid,fx,fy,variant,&bmp,&w,&h,&left,&top,&adv)){
      printf("{\"key\":\"");esc(key);printf("\",\"error\":\"raster\"}\n");errors++;free(bmp);continue;}
    int embed=!strcmp(out,"-");
    if(!embed&&write_pgm(out,bmp,w,h)){printf("{\"key\":\"");esc(key);printf("\",\"error\":\"write\"}\n");errors++;}
    else{printf("{\"key\":\"");esc(key);
      printf("\",\"glyph_id\":%u,\"frac_x_64\":%d,\"frac_y_64\":%d,\"variant\":\"%s\",\"bitmap_w\":%d,\"bitmap_h\":%d,"
             "\"bitmap_left\":%d,\"bitmap_top\":%d,\"ft_advance_26_6\":%ld",gid,fx,fy,variant,w,h,left,top,adv);
      if(embed){printf(",\"bitmap_hex\":\"");for(long i=0;i<(long)w*h;i++)printf("%02x",bmp[i]);printf("\"");}
      else{printf(",\"pgm\":\"");esc(out);printf("\"");}
      printf("}\n");}
    fflush(stdout); free(bmp);
  }
  return errors?1:0;
}

static int mode_render(void){
  int errors=0; char*line=NULL; size_t cap=0; ssize_t n;
  while((n=getline(&line,&cap,stdin))>0){
    while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
    if(!n)continue;
    char*f[10]; int nf=split(line,f,10);
    if(nf<10){fprintf(stderr,"render linha invalida nf=%d\n",nf);errors++;continue;}
    const char*id=f[0],*fontpath=f[1]; int size=atoi(f[2]),W=atoi(f[3]),H=atoi(f[4]);
    int ox=atoi(f[5]),oy=atoi(f[6]); const char*variant=f[7],*out=f[8]; char*spec=f[9];
    FT_Face face=get_face(fontpath,size,"-");
    if(!face){printf("{\"id\":\"");esc(id);printf("\",\"error\":\"FT_New_Face\"}\n");errors++;continue;}
    float*cov=calloc((size_t)W*H,sizeof(float));
    int ng=0; char*save=NULL;
    for(char*t=strtok_r(spec,";",&save);t;t=strtok_r(NULL,";",&save)){
      unsigned gid; long ax,ay; int am;
      if(sscanf(t,"%u,%ld,%ld,%d",&gid,&ax,&ay,&am)!=4){errors++;continue;}
      ng++;
      long gx=(long)ox*64+ax, gy=(long)oy*64-ay; // ay=y_offset HB p/ cima; gy=origem na imagem
      int ix=(int)floor(gx/64.0), iy=(int)floor(gy/64.0);
      int fx=(int)(gx-(long)ix*64), fy=-(int)(gy-(long)iy*64); // translate outline: y p/ cima
      unsigned char*bmp=NULL; int w,h,left,top; long adv;
      if(raster_glyph(face,gid,fx,fy,variant,&bmp,&w,&h,&left,&top,&adv)){errors++;free(bmp);continue;}
      double alpha=am/1000.0;
      for(int r=0;r<h;r++)for(int c=0;c<w;c++){
        int X=ix+left+c, Y=iy-top+r;
        if(X<0||Y<0||X>=W||Y>=H)continue;
        double a=bmp[r*w+c]/255.0*alpha;
        float*dst=&cov[Y*W+X]; *dst=(float)(1.0-(1.0-*dst)*(1.0-a));
      }
      free(bmp);
    }
    unsigned char*img=malloc((size_t)W*H);
    for(long i=0;i<(long)W*H;i++)img[i]=(unsigned char)lround(255.0*cov[i]);
    if(write_pgm(out,img,W,H))errors++;
    printf("{\"id\":\"");esc(id);printf("\",\"glyphs_renderizados\":%d,\"W\":%d,\"H\":%d,\"variant\":\"%s\",\"pgm\":\"",
      ng,W,H,variant);esc(out);printf("\"}\n");fflush(stdout);
    free(cov);free(img);
  }
  return errors?1:0;
}

int main(int argc,char**argv){
  if(FT_Init_FreeType(&FT)){fprintf(stderr,"FT init fail\n");return 1;}
  if(argc<2){fprintf(stderr,"uso: shape|bitmaps|render\n");return 2;}
  if(!strcmp(argv[1],"shape"))return mode_shape();
  if(!strcmp(argv[1],"bitmaps"))return mode_bitmaps();
  if(!strcmp(argv[1],"render"))return mode_render();
  fprintf(stderr,"modo desconhecido\n");return 2;
}
