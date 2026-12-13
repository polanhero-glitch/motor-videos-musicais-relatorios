// Frente D (E6) fonte variavel: mesmas coordenadas -> hb_font_set_variations + FT_Set_Var_Design_Coordinates.
// Modos:
//  info  <font>
//  probe <font> <coords_hb|-> <coords_ft|-> <ordem:ft_hb|hb_ft>
//  shape (stdin TSV): id \t font \t size \t funcs(ft|ot) \t coords(-|tag=val,...) \t features(-|csv) \t texto
//  render <font> <size> <funcs> <coords|-> <features|-> <texto> <pgm> <W> <H> <ox> <oy> <posicoes|-> <coords_por_glifo|->
// Advances HB em 1/64px (scale=size*64); FT scaled 26.6 (=1/64px); FT design em unidades de fonte.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <hb.h>
#include <hb-ft.h>
#include <hb-ot.h>
#include <ft2build.h>
#include FT_FREETYPE_H
#include FT_MULTIPLE_MASTERS_H
#include FT_OUTLINE_H
#include <freetype/ftbbox.h>
static FT_Library FT;
static void esc(const char*s){for(;*s;s++){unsigned char c=*s; if(c=='"'||c=='\\')printf("\\%c",c); else if(c<0x20)printf("\\u%04x",c); else putchar(c);}}
static double now_ms(void){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return ts.tv_sec*1000.0+ts.tv_nsec/1e6;}
typedef struct{char tag[5];float val;} Coord;
static int parse_coords(const char*s,Coord*out,int max){
 if(!s||!strcmp(s,"-")||!*s)return 0;
 char tmp[1024];strncpy(tmp,s,1023);tmp[1023]=0;int n=0;
 for(char*t=strtok(tmp,",");t&&n<max;t=strtok(NULL,",")){
   char*eq=strchr(t,'=');if(!eq)continue;*eq=0;
   memset(out[n].tag,0,5);strncpy(out[n].tag,t,4);out[n].val=strtof(eq+1,NULL);n++;}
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
static void print_axes_ft(FT_Face face){
 FT_MM_Var*mm=NULL;printf("\"eixos_ft\":[");
 if(!FT_Get_MM_Var(face,&mm)){
  for(unsigned i=0;i<mm->num_axis;i++){char tag[5];axis_tag(mm,i,tag);
   printf("%s{\"tag\":\"%s\",\"nome\":\"",i?",":"",tag);esc(mm->axis[i].name?mm->axis[i].name:"");
   printf("\",\"min\":%.4f,\"default\":%.4f,\"max\":%.4f}",mm->axis[i].minimum/65536.0,mm->axis[i].def/65536.0,mm->axis[i].maximum/65536.0);}
  printf("],\"instancias_nomeadas_ft\":%u",mm->num_namedstyles);
  FT_Done_MM_Var(FT,mm);
 } else printf("],\"instancias_nomeadas_ft\":0");
}
static void print_readback(FT_Face face,hb_font_t*font){
 FT_MM_Var*mm=NULL;int na=0;
 if(!FT_Get_MM_Var(face,&mm)){na=mm->num_axis;}
 FT_Fixed*ftc=malloc(sizeof(FT_Fixed)*(na?na:1));
 int e=na?FT_Get_Var_Design_Coordinates(face,na,ftc):-1;
 printf("\"ft_coords_readback\":{");
 for(int i=0;i<na;i++){char tag[5];axis_tag(mm,i,tag);printf("%s\"%s\":%.4f",i?",":"",tag,e?0:ftc[i]/65536.0);}
 printf("},\"hb_coords_design_readback\":[");
 unsigned len=0;const float*dc=font?hb_font_get_var_coords_design(font,&len):NULL;
 for(unsigned i=0;i<len;i++)printf("%s%.4f",i?",":"",dc[i]);
 printf("],\"hb_coords_normalized_readback\":[");
 len=0;const int*nc=font?hb_font_get_var_coords_normalized(font,&len):NULL;
 for(unsigned i=0;i<len;i++)printf("%s%d",i?",":"",nc[i]);
 printf("]");
 free(ftc);if(mm)FT_Done_MM_Var(FT,mm);
}
static hb_font_t*make_font(FT_Face face,const char*funcs,int size){
 hb_font_t*font;
 if(!strcmp(funcs,"ot")){
   hb_face_t*hf=hb_ft_face_create(face,NULL);
   font=hb_font_create(hf);hb_face_destroy(hf);
   hb_ot_font_set_funcs(font);
 } else font=hb_ft_font_create(face,NULL);
 hb_font_set_scale(font,size*64,size*64);
 return font;
}
static unsigned shape_text(hb_font_t*font,const char*feats,const char*text,hb_buffer_t**out){
 hb_buffer_t*buf=hb_buffer_create();
 hb_buffer_set_cluster_level(buf,HB_BUFFER_CLUSTER_LEVEL_MONOTONE_GRAPHEMES);
 hb_buffer_add_utf8(buf,text,-1,0,-1);
 hb_buffer_set_direction(buf,HB_DIRECTION_LTR);
 hb_buffer_set_script(buf,HB_SCRIPT_LATIN);
 hb_buffer_set_language(buf,hb_language_from_string("pt",2));
 hb_feature_t fv[16];int nfv=0;
 if(feats&&strcmp(feats,"-")){char tmp[256];strncpy(tmp,feats,255);tmp[255]=0;
  for(char*t=strtok(tmp,",");t&&nfv<16;t=strtok(NULL,","))if(hb_feature_from_string(t,-1,&fv[nfv]))nfv++;}
 hb_shape(font,buf,fv,nfv);
 *out=buf;
 unsigned ng;hb_buffer_get_glyph_infos(buf,&ng);return ng;
}
// detalhe FT de um glifo nas coords atuais da face; imprime campos JSON (sem chaves externas)
static void print_ft_glyph(FT_Face face,unsigned gid){
 long adv_design=-1,adv_scaled=-1;int npts=-1,ncont=-1;
 long bx0=0,by0=0,bx1=0,by1=0,cx0=0,cy0=0,cx1=0,cy1=0;unsigned long long h=1469598103934665603ULL;
 if(!FT_Load_Glyph(face,gid,FT_LOAD_NO_SCALE|FT_LOAD_NO_HINTING)){
   adv_design=face->glyph->metrics.horiAdvance;
   npts=face->glyph->outline.n_points;ncont=face->glyph->outline.n_contours;
   FT_BBox bb;FT_Outline_Get_BBox(&face->glyph->outline,&bb);
   bx0=bb.xMin;by0=bb.yMin;bx1=bb.xMax;by1=bb.yMax;
   FT_BBox cb;FT_Outline_Get_CBox(&face->glyph->outline,&cb);
   cx0=cb.xMin;cy0=cb.yMin;cx1=cb.xMax;cy1=cb.yMax;
   for(int i=0;i<npts;i++){long v[3]={face->glyph->outline.points[i].x,face->glyph->outline.points[i].y,face->glyph->outline.tags[i]};
     for(int k=0;k<3;k++){h^=(unsigned long long)(v[k]+1000003L);h*=1099511628211ULL;}}
 }
 if(!FT_Load_Glyph(face,gid,FT_LOAD_NO_HINTING))adv_scaled=face->glyph->advance.x;
 printf("\"ft_advance_design\":%ld,\"ft_advance_scaled_26_6\":%ld,\"ft_outline_points\":%d,\"ft_outline_contours\":%d,"
        "\"ft_bbox_design\":{\"x_min\":%ld,\"y_min\":%ld,\"x_max\":%ld,\"y_max\":%ld},\"ft_cbox_design\":{\"x_min\":%ld,\"y_min\":%ld,\"x_max\":%ld,\"y_max\":%ld},\"ft_outline_checksum_fnv1a\":\"%016llx\"",
        adv_design,adv_scaled,npts,ncont,bx0,by0,bx1,by1,cx0,cy0,cx1,cy1,h);
}
static int mode_info(const char*path){
 FT_Face face;if(FT_New_Face(FT,path,0,&face)){printf("{\"error\":\"FT_New_Face\"}\n");return 1;}
 printf("{\"font\":\"");esc(path);
 printf("\",\"family\":\"");esc(face->family_name?face->family_name:"");
 printf("\",\"style\":\"");esc(face->style_name?face->style_name:"");
 printf("\",\"upem\":%d,\"num_glyphs\":%ld,\"has_multiple_masters\":%s,",face->units_per_EM,face->num_glyphs,FT_HAS_MULTIPLE_MASTERS(face)?"true":"false");
 print_axes_ft(face);
 hb_font_t*font=make_font(face,"ft",100);
 printf(",\"has_fvar_hb\":%s,",hb_ot_var_has_data(hb_font_get_face(font))?"true":"false");
 print_readback(face,font);
 printf(",\"hb_version\":\"%s\",\"ft_version\":\"%d.%d.%d\"}\n",hb_version_string(),FREETYPE_MAJOR,FREETYPE_MINOR,FREETYPE_PATCH);
 return 0;
}
static int mode_probe(const char*path,const char*chb,const char*cft,const char*ordem){
 FT_Face face;if(FT_New_Face(FT,path,0,&face))return 1;
 FT_Set_Pixel_Sizes(face,0,100);
 hb_font_t*font=make_font(face,"ft",100);
 Coord a[16],b[16];int na=parse_coords(chb,a,16),nb=parse_coords(cft,b,16);
 if(!strcmp(ordem,"hb_ft")){apply_coords(face,font,a,na,0,1);apply_coords(face,font,b,nb,1,0);}
 else{apply_coords(face,font,b,nb,1,0);apply_coords(face,font,a,na,0,1);}
 printf("{\"font\":\"");esc(path);printf("\",\"ordem\":\"%s\",\"coords_hb_pedidas\":\"%s\",\"coords_ft_pedidas\":\"%s\",",ordem,chb,cft);
 print_readback(face,font);printf("}\n");return 0;
}
static void do_shape_line(char*id,char*path,int size,char*funcs,char*coords_s,char*feats,char*text){
 FT_Face face;
 if(FT_New_Face(FT,path,0,&face)){printf("{\"id\":\"%s\",\"error\":\"FT_New_Face\"}\n",id);return;}
 FT_Set_Pixel_Sizes(face,0,size);
 hb_font_t*font=make_font(face,funcs,size);
 Coord cs[16];int ncs=parse_coords(coords_s,cs,16);
 int applied=0;
 if(ncs>0)applied=apply_coords(face,font,cs,ncs,1,1); // FT primeiro, depois HB, mesmas coords
 hb_buffer_t*buf;unsigned ng=shape_text(font,feats,text,&buf);
 hb_glyph_info_t*info=hb_buffer_get_glyph_infos(buf,&ng);
 hb_glyph_position_t*pos=hb_buffer_get_glyph_positions(buf,&ng);
 long total=0;for(unsigned i=0;i<ng;i++)total+=pos[i].x_advance;
 printf("{\"id\":\"");esc(id);printf("\",\"font\":\"");esc(path);
 printf("\",\"size_px\":%d,\"funcs\":\"%s\",\"coords_pedidas\":\"%s\",\"coords_aplicadas_eixos\":%d,\"features\":\"%s\",\"texto\":\"",size,funcs,coords_s,applied,feats);
 esc(text);printf("\",\"upem\":%d,\"total_x_advance_1_64px\":%ld,\"total_px\":%.4f,",face->units_per_EM,total,total/64.0);
 print_readback(face,font);
 printf(",\"glyphs\":[");
 long ax=0,ay=0;
 for(unsigned i=0;i<ng;i++){
   char gname[64]="";hb_font_get_glyph_name(font,info[i].codepoint,gname,sizeof gname);
   hb_glyph_extents_t ext;int have=hb_font_get_glyph_extents(font,info[i].codepoint,&ext);
   int hadv=hb_font_get_glyph_h_advance(font,info[i].codepoint);
   printf("%s{\"visual_index\":%u,\"glyph_id\":%u,\"glyph_name\":\"",i?",":"",i,info[i].codepoint);esc(gname);
   printf("\",\"cluster_byte\":%u,\"x_advance\":%d,\"y_advance\":%d,\"x_offset\":%d,\"y_offset\":%d,\"abs_x\":%ld,\"abs_y\":%ld,\"hb_glyph_h_advance\":%d,\"hb_extents\":",
     info[i].cluster,pos[i].x_advance,pos[i].y_advance,pos[i].x_offset,pos[i].y_offset,ax+pos[i].x_offset,ay+pos[i].y_offset,hadv);
   if(have)printf("{\"x_bearing\":%d,\"y_bearing\":%d,\"width\":%d,\"height\":%d},",ext.x_bearing,ext.y_bearing,ext.width,ext.height);
   else printf("null,");
   print_ft_glyph(face,info[i].codepoint);
   printf("}");
   ax+=pos[i].x_advance;ay+=pos[i].y_advance;
 }
 printf("]}\n");fflush(stdout);
 hb_buffer_destroy(buf);hb_font_destroy(font);FT_Done_Face(face);
}
static int mode_shape(void){
 char*line=NULL;size_t cap=0;ssize_t n;
 while((n=getline(&line,&cap,stdin))>0){
  while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
  char*f[7];int nf=0;f[nf++]=line;
  for(char*q=line;*q&&nf<7;q++)if(*q=='\t'){*q=0;f[nf++]=q+1;}
  if(nf<7){fprintf(stderr,"linha invalida nf=%d\n",nf);continue;}
  do_shape_line(f[0],f[1],atoi(f[2]),f[3],f[4],f[5],f[6]);
 }
 return 0;
}
static int mode_render(int argc,char**argv){
 // render font size funcs coords feats texto pgm W H ox oy posicoes coords_por_glifo
 if(argc<14){fprintf(stderr,"render args insuficientes\n");return 2;}
 double t0=now_ms();
 const char*path=argv[2];int size=atoi(argv[3]);const char*funcs=argv[4];
 const char*coords_s=argv[5];const char*feats=argv[6];const char*text=argv[7];
 const char*pgm=argv[8];int W=atoi(argv[9]),H=atoi(argv[10]);
 double ox=atof(argv[11]),oy=atof(argv[12]);
 const char*pos_s=argv[13];const char*cpg_s=argc>14?argv[14]:"-";
 FT_Face face;if(FT_New_Face(FT,path,0,&face)){printf("{\"error\":\"FT_New_Face\"}\n");return 1;}
 FT_Set_Pixel_Sizes(face,0,size);
 hb_font_t*font=make_font(face,funcs,size);
 Coord cs[16];int ncs=parse_coords(coords_s,cs,16);
 if(ncs>0)apply_coords(face,font,cs,ncs,1,1);
 hb_buffer_t*buf;unsigned ng=shape_text(font,feats,text,&buf);
 hb_glyph_info_t*info=hb_buffer_get_glyph_infos(buf,&ng);
 hb_glyph_position_t*pos=hb_buffer_get_glyph_positions(buf,&ng);
 long total=0;for(unsigned i=0;i<ng;i++)total+=pos[i].x_advance;
 // posicoes fixas opcionais
 double *fx=NULL,*fy=NULL;int nfixed=0;
 if(strcmp(pos_s,"-")){
   fx=malloc(sizeof(double)*64);fy=malloc(sizeof(double)*64);
   char tmp[4096];strncpy(tmp,pos_s,4095);tmp[4095]=0;
   for(char*t=strtok(tmp,";");t&&nfixed<64;t=strtok(NULL,";")){double x=0,y=0;sscanf(t,"%lf,%lf",&x,&y);fx[nfixed]=x/64.0;fy[nfixed]=y/64.0;nfixed++;}
 }
 // coords por glifo opcionais
 char (*cpg)[256]=NULL;int ncpg=0;
 if(strcmp(cpg_s,"-")){
   cpg=malloc(256*64);char tmp[8192];strncpy(tmp,cpg_s,8191);tmp[8191]=0;
   for(char*t=strtok(tmp,";");t&&ncpg<64;t=strtok(NULL,";")){strncpy(cpg[ncpg],t,255);cpg[ncpg][255]=0;ncpg++;}
 }
 unsigned char*img=malloc((size_t)W*H);memset(img,255,(size_t)W*H);
 long ax=0,ay=0;int ink_x0=W,ink_y0=H,ink_x1=-1,ink_y1=-1;
 printf("{\"font\":\"");esc(path);
 printf("\",\"size_px\":%d,\"funcs\":\"%s\",\"coords_pedidas\":\"%s\",\"features\":\"%s\",\"texto\":\"",size,funcs,coords_s,feats);esc(text);
 printf("\",\"pgm\":\"");esc(pgm);
 printf("\",\"W\":%d,\"H\":%d,\"origem\":[%.2f,%.2f],\"layout\":\"%s\",\"coords_por_glifo\":\"%s\",\"total_x_advance_1_64px\":%ld,\"total_px\":%.4f,\"glyphs\":[",
   W,H,ox,oy,nfixed?"fixo":"reflow",ncpg?"sim":"nao",total,total/64.0);
 for(unsigned i=0;i<ng;i++){
   double gx,gy;
   if(nfixed&&(int)i<nfixed){gx=ox+fx[i];gy=oy-fy[i];}
   else{gx=ox+(ax+pos[i].x_offset)/64.0;gy=oy-(ay+pos[i].y_offset)/64.0;}
   if(ncpg&&(int)i<ncpg){Coord g[16];int ngc=parse_coords(cpg[i],g,16);apply_coords(face,NULL,g,ngc,1,0);}
   char gname[64]="";hb_font_get_glyph_name(font,info[i].codepoint,gname,sizeof gname);
   long ft_adv=-1;int bl=0,bt=0,bw=0,bh=0;
   if(!FT_Load_Glyph(face,info[i].codepoint,FT_LOAD_NO_HINTING)){
     ft_adv=face->glyph->advance.x;
     if(!FT_Render_Glyph(face->glyph,FT_RENDER_MODE_NORMAL)){
       FT_Bitmap*b=&face->glyph->bitmap;bl=face->glyph->bitmap_left;bt=face->glyph->bitmap_top;bw=b->width;bh=b->rows;
       int px0=(int)lround(gx)+bl,py0=(int)lround(gy)-bt;
       for(int r=0;r<bh;r++)for(int c=0;c<bw;c++){
         int X=px0+c,Y=py0+r;if(X<0||Y<0||X>=W||Y>=H)continue;
         unsigned a=b->buffer[r*abs(b->pitch)+c];
         unsigned char*dst=&img[Y*W+X];*dst=(unsigned char)((*dst)*(255-a)/255);
         if(a>0){if(X<ink_x0)ink_x0=X;if(Y<ink_y0)ink_y0=Y;if(X>ink_x1)ink_x1=X;if(Y>ink_y1)ink_y1=Y;}
       }
     }
   }
   printf("%s{\"visual_index\":%u,\"glyph_id\":%u,\"glyph_name\":\"",i?",":"",i,info[i].codepoint);esc(gname);
   printf("\",\"cluster_byte\":%u,\"x_advance\":%d,\"x_offset\":%d,\"y_offset\":%d,\"pos_x_px\":%.4f,\"pos_y_px\":%.4f,\"ft_advance_scaled_26_6\":%ld,\"bitmap_left\":%d,\"bitmap_top\":%d,\"bitmap_w\":%d,\"bitmap_h\":%d,\"coords_glifo\":\"%s\"}",
     info[i].cluster,pos[i].x_advance,pos[i].x_offset,pos[i].y_offset,gx,gy,ft_adv,bl,bt,bw,bh,(ncpg&&(int)i<ncpg)?cpg[i]:"-");
   ax+=pos[i].x_advance;ay+=pos[i].y_advance;
 }
 FILE*f=fopen(pgm,"wb");fprintf(f,"P5\n%d %d\n255\n",W,H);fwrite(img,1,(size_t)W*H,f);fclose(f);
 printf("],\"ink_bbox_px\":[%d,%d,%d,%d],\"elapsed_ms_interno\":%.3f}\n",ink_x0,ink_y0,ink_x1,ink_y1,now_ms()-t0);
 return 0;
}
int main(int argc,char**argv){
 if(FT_Init_FreeType(&FT)){fprintf(stderr,"FT init fail\n");return 1;}
 if(argc<2){fprintf(stderr,"uso: info|probe|shape|render\n");return 2;}
 if(!strcmp(argv[1],"info"))return mode_info(argv[2]);
 if(!strcmp(argv[1],"probe"))return mode_probe(argv[2],argv[3],argv[4],argv[5]);
 if(!strcmp(argv[1],"shape"))return mode_shape();
 if(!strcmp(argv[1],"render"))return mode_render(argc,argv);
 fprintf(stderr,"modo desconhecido\n");return 2;
}
