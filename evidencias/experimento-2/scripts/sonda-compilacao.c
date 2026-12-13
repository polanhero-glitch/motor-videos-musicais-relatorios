/* Sonda minima Frente A: prova que HarfBuzz+FreeType+Pango+Cairo compilam/linkam
   com headers do sistema e shapeiam (sem instalar nada). Nao e o nucleo. */
#include <stdio.h>
#include <hb.h>
#include <hb-ft.h>
#include <ft2build.h>
#include FT_FREETYPE_H
#include FT_MULTIPLE_MASTERS_H
#include <pango/pango.h>
#include <cairo/cairo.h>

int main(int argc, char **argv) {
    printf("harfbuzz %s\n", hb_version_string());
    FT_Library ft; FT_Init_FreeType(&ft);
    FT_Int maj, min, pat; FT_Library_Version(ft, &maj, &min, &pat);
    printf("freetype %d.%d.%d\n", maj, min, pat);
    printf("pango %s\n", pango_version_string());
    printf("cairo %s\n", cairo_version_string());
    if (argc < 2) return 0;
    FT_Face face;
    if (FT_New_Face(ft, argv[1], 0, &face)) { printf("FT_New_Face falhou\n"); return 1; }
    printf("face %s %s glyphs=%ld var=%d\n", face->family_name, face->style_name,
           face->num_glyphs, (int)FT_HAS_MULTIPLE_MASTERS(face));
    FT_MM_Var *mm = NULL;
    if (FT_Get_MM_Var(face, &mm) == 0 && mm) {
        for (FT_UInt i = 0; i < mm->num_axis; i++)
            printf("axis %s min=%ld def=%ld max=%ld\n", mm->axis[i].name,
                   mm->axis[i].minimum >> 16, mm->axis[i].def >> 16, mm->axis[i].maximum >> 16);
    }
    FT_Set_Char_Size(face, 0, 100 * 64, 72, 72);
    hb_font_t *font = hb_ft_font_create(face, NULL);
    const char *txt = argc > 2 ? argv[2] : "coração fi AV";
    hb_buffer_t *buf = hb_buffer_create();
    hb_buffer_add_utf8(buf, txt, -1, 0, -1);
    hb_buffer_set_direction(buf, HB_DIRECTION_LTR);
    hb_buffer_set_script(buf, HB_SCRIPT_LATIN);
    hb_buffer_set_language(buf, hb_language_from_string("pt", -1));
    hb_shape(font, buf, NULL, 0);
    unsigned n; hb_glyph_info_t *info = hb_buffer_get_glyph_infos(buf, &n);
    hb_glyph_position_t *pos = hb_buffer_get_glyph_positions(buf, &n);
    printf("shape '%s' -> %u glyphs\n", txt, n);
    for (unsigned i = 0; i < n; i++)
        printf(" gid=%u cluster=%u adv=%.2f off=(%.2f,%.2f)\n", info[i].codepoint,
               info[i].cluster, pos[i].x_advance / 64.0, pos[i].x_offset / 64.0, pos[i].y_offset / 64.0);
    return 0;
}
