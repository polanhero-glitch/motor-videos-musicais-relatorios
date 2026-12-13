// Helper HarfBuzz+FreeType. Entrada TSV stdin: id \t font \t size_px \t features(csv tag=val ou -) \t cluster_level(0,1,2) \t texto_utf8
// Saida: JSON por linha (header+glifos). Advances/offsets em unidades hb (scale=size*64 => 1/64 px).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <hb.h>
#include <hb-ft.h>
#include <hb-ot.h>
#include <ft2build.h>
#include FT_FREETYPE_H
static void esc(const char*s){for(;*s;s++){unsigned char c=*s; if(c=='"'||c=='\\')printf("\\%c",c); else if(c<0x20)printf("\\u%04x",c); else putchar(c);}}
int main(void){
 FT_Library ft; if(FT_Init_FreeType(&ft)){fprintf(stderr,"FT init fail\n");return 1;}
 char *line=NULL; size_t cap=0; ssize_t n;
 while((n=getline(&line,&cap,stdin))>0){
  while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
  char *f[6]; int nf=0; char *p=line;
  f[nf++]=p; for(char*q=line;*q&&nf<6;q++) if(*q=='\t'){*q=0;f[nf++]=q+1;}
  if(nf<6){fprintf(stderr,"linha invalida nf=%d\n",nf);continue;}
  const char*id=f[0],*fontpath=f[1]; int size=atoi(f[2]); const char*feats=f[3]; int cl=atoi(f[4]); const char*text=f[5];
  FT_Face face; if(FT_New_Face(ft,fontpath,0,&face)){printf("{\"id\":\"%s\",\"error\":\"FT_New_Face\"}\n",id);continue;}
  FT_Set_Pixel_Sizes(face,0,size);
  hb_font_t*font=hb_ft_font_create(face,NULL);
  hb_font_set_scale(font,size*64,size*64);
  hb_buffer_t*buf=hb_buffer_create();
  hb_buffer_set_cluster_level(buf,(hb_buffer_cluster_level_t)cl);
  hb_buffer_add_utf8(buf,text,-1,0,-1);
  hb_buffer_set_direction(buf,HB_DIRECTION_LTR);
  hb_buffer_set_script(buf,HB_SCRIPT_LATIN);
  hb_buffer_set_language(buf,hb_language_from_string("pt",2));
  hb_feature_t fv[16]; int nfv=0;
  if(strcmp(feats,"-")!=0){ char tmp[256]; strncpy(tmp,feats,255); tmp[255]=0;
    for(char*t=strtok(tmp,",");t&&nfv<16;t=strtok(NULL,",")) if(hb_feature_from_string(t,-1,&fv[nfv])) nfv++; }
  hb_shape(font,buf,fv,nfv);
  unsigned ng; hb_glyph_info_t*info=hb_buffer_get_glyph_infos(buf,&ng);
  hb_glyph_position_t*pos=hb_buffer_get_glyph_positions(buf,&ng);
  long total=0; for(unsigned i=0;i<ng;i++) total+=pos[i].x_advance;
  int has_fvar=hb_ot_var_has_data(hb_font_get_face(font));
  printf("{\"id\":\"");esc(id);printf("\",\"font\":\"");esc(fontpath);
  printf("\",\"size_px\":%d,\"features\":\"%s\",\"cluster_level\":%d,\"direction\":\"ltr\",\"script\":\"Latn\",\"language\":\"pt\",\"scale\":%d,\"unit\":\"1/64px\",\"upem\":%d,\"has_fvar\":%s,\"hb_version\":\"%s\",\"ft_version\":\"%d.%d.%d\",\"total_x_advance\":%ld,\"glyphs\":[",
    size,feats,cl,size*64,face->units_per_EM,has_fvar?"true":"false",hb_version_string(),
    FREETYPE_MAJOR,FREETYPE_MINOR,FREETYPE_PATCH,total);
  long ax=0,ay=0;
  for(unsigned i=0;i<ng;i++){
    char gname[64]=""; hb_font_get_glyph_name(font,info[i].codepoint,gname,sizeof gname);
    hb_glyph_extents_t ext; int have_ext=hb_font_get_glyph_extents(font,info[i].codepoint,&ext);
    int npts=-1,ncont=-1;
    if(!FT_Load_Glyph(face,info[i].codepoint,FT_LOAD_NO_SCALE)){npts=face->glyph->outline.n_points;ncont=face->glyph->outline.n_contours;}
    unsigned flags=hb_glyph_info_get_glyph_flags(&info[i]);
    printf("%s{\"visual_index\":%u,\"glyph_id\":%u,\"glyph_name\":\"",i?",":"",i,info[i].codepoint);esc(gname);
    printf("\",\"cluster_byte\":%u,\"x_advance\":%d,\"y_advance\":%d,\"x_offset\":%d,\"y_offset\":%d,\"abs_x\":%ld,\"abs_y\":%ld,\"unsafe_to_break\":%s,\"extents\":",
      info[i].cluster,pos[i].x_advance,pos[i].y_advance,pos[i].x_offset,pos[i].y_offset,ax+pos[i].x_offset,ay+pos[i].y_offset,
      (flags&HB_GLYPH_FLAG_UNSAFE_TO_BREAK)?"true":"false");
    if(have_ext)printf("{\"x_bearing\":%d,\"y_bearing\":%d,\"width\":%d,\"height\":%d}",ext.x_bearing,ext.y_bearing,ext.width,ext.height); else printf("null");
    printf(",\"outline_points\":%d,\"outline_contours\":%d}",npts,ncont);
    ax+=pos[i].x_advance; ay+=pos[i].y_advance;
  }
  printf("]}\n"); fflush(stdout);
  hb_buffer_destroy(buf); hb_font_destroy(font); FT_Done_Face(face);
 }
 return 0;
}
