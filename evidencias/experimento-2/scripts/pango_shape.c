// Helper Pango: stdin TSV id \t font_desc(ex "Noto Sans 100") \t features(csv ou -) \t texto
// Saida JSON/linha: runs com glyph id, log_cluster (byte), width/x/y_offset em unidades Pango (1024/px)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pango/pango.h>
#include <pango/pangocairo.h>
static void esc(const char*s){for(;*s;s++){unsigned char c=*s; if(c=='"'||c=='\\')printf("\\%c",c); else if(c<0x20)printf("\\u%04x",c); else putchar(c);}}
int main(void){
 PangoFontMap*fm=pango_cairo_font_map_new(); PangoContext*ctx=pango_font_map_create_context(fm);
 char*line=NULL;size_t cap=0;ssize_t n;
 while((n=getline(&line,&cap,stdin))>0){
  while(n>0&&(line[n-1]=='\n'||line[n-1]=='\r'))line[--n]=0;
  char*f[4];int nf=0;f[nf++]=line;for(char*q=line;*q&&nf<4;q++)if(*q=='\t'){*q=0;f[nf++]=q+1;}
  if(nf<4)continue;
  PangoLayout*lay=pango_layout_new(ctx);
  PangoFontDescription*fd=pango_font_description_from_string(f[1]);
  pango_layout_set_font_description(lay,fd);
  pango_layout_set_text(lay,f[3],-1);
  if(strcmp(f[2],"-")!=0){PangoAttrList*al=pango_attr_list_new();
    char*feat=g_strdup_printf("%s",f[2]); // ex kern=0,liga=0 -> sintaxe pango: "kern 0, liga 0" feita pelo chamador
    pango_attr_list_insert(al,pango_attr_font_features_new(feat));g_free(feat);
    pango_layout_set_attributes(lay,al);pango_attr_list_unref(al);}
  int w,h; pango_layout_get_size(lay,&w,&h);
  printf("{\"id\":\"");esc(f[0]);printf("\",\"font_desc\":\"");esc(f[1]);
  printf("\",\"features\":\"%s\",\"unit\":\"pango_1/1024px\",\"total_width\":%d,\"height\":%d,\"runs\":[",f[2],w,h);
  PangoLayoutIter*it=pango_layout_get_iter(lay); int first=1; long ax=0;
  do{ PangoLayoutRun*run=pango_layout_iter_get_run_readonly(it); if(!run)continue;
    PangoGlyphString*gs=run->glyphs;
    char*used=pango_font_description_to_string(pango_font_describe(run->item->analysis.font));
    printf("%s{\"font_used\":\"",first?"":",");esc(used);g_free(used);
    printf("\",\"item_offset_byte\":%d,\"item_length_bytes\":%d,\"level\":%d,\"glyphs\":[",run->item->offset,run->item->length,run->item->analysis.level);
    for(int i=0;i<gs->num_glyphs;i++){PangoGlyphInfo*gi=&gs->glyphs[i];
      printf("%s{\"visual_index\":%d,\"glyph_id\":%u,\"log_cluster_byte\":%d,\"width\":%d,\"x_offset\":%d,\"y_offset\":%d,\"abs_x\":%ld}",
        i?",":"",i,gi->glyph,gs->log_clusters?gs->log_clusters[i]:-1,gi->geometry.width,gi->geometry.x_offset,gi->geometry.y_offset,ax+gi->geometry.x_offset);
      ax+=gi->geometry.width;}
    printf("]}"); first=0;
  }while(pango_layout_iter_next_run(it));
  printf("]}\n");fflush(stdout);
  pango_layout_iter_free(it);g_object_unref(lay);pango_font_description_free(fd);
 }
 return 0;
}
