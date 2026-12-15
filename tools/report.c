/* report: what a student sees after a step (report.h). */
#include <stdio.h>
#include <string.h>

#include "report.h"
#include "rows.h"

/* By name, not by position, so a kind added to screen.h anywhere in its list (SCREEN_LABEL, 057: a CAS
   label on Y) cannot shift the names of the others. */
const char *kr_kind(int kind)
{
    switch (kind) {
    case SCREEN_VALUE: return "value";
    case SCREEN_ENTRY: return "entry";
    case SCREEN_EQN: return "eqn";
    case SCREEN_PROGRAM: return "program";
    case SCREEN_MESSAGE: return "message";
    case SCREEN_PROMPT: return "prompt";
    case SCREEN_VIEW: return "view";
    case SCREEN_LABEL: return "label";
    default: return "?";
    }
}

int kr_graph_line(const screen_page *page, const char *id, char *out, size_t cap)
{
    if (cap) out[0] = '\0';
    if (!page->graph_on) return 0;
    const screen_graph_text *g = &page->graph;
    int n = snprintf(out, cap, "GRAPH\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n", id, g->readout, g->xmin, g->xmax, g->ymin,
                     g->ymax, g->note);
    return n < 0 || (size_t)n >= cap ? -1 : n;
}

int kr_drawn_line(const screen_page *page, const char *id, char *out, size_t cap)
{
    if (cap) out[0] = '\0';
    if (!page->textbook_on) return 0;
    int n = snprintf(out, cap, "DRAWN\t%s\t%s\n", id, page->drawn);
    return n < 0 || (size_t)n >= cap ? -1 : n;
}

/* A stack level as exact text: a complex number as its two parts joined by "i"; a vector as its elements in
   brackets, "[3,-4]" (the vectors' own form, T364: vec-01's student run compares them); "" for anything else. A
   coincidence in X alone (a stray digit that still lands on the right X) must not pass, so all four
   levels are reported. */
static void level_text(const ab_val *v, char *out, size_t cap)
{
    out[0] = '\0';
    if (v->kind == AB_REAL) abn_to_text(&v->re, out, (int)cap);
    else if (v->kind == AB_COMPLEX) {
        char re[96], im[96];
        abn_to_text(&v->re, re, sizeof re);
        abn_to_text(&v->im, im, sizeof im);
        snprintf(out, cap, "%si%s", re, im);
    } else if (v->kind == AB_VECTOR && v->len >= 1 && v->len <= 3) {
        const abn *el[3] = {&v->re, &v->im, &v->p3};
        char part[3][ABN_TEXT_MAX];   /* 3 x 63 + 4 fits the 200 kr_report gives */
        for (int i = 0; i < v->len; i++) abn_to_text(el[i], part[i], sizeof part[i]);
        if (v->len == 1) snprintf(out, cap, "[%s]", part[0]);
        else if (v->len == 2) snprintf(out, cap, "[%s,%s]", part[0], part[1]);
        else snprintf(out, cap, "[%s,%s,%s]", part[0], part[1], part[2]);
    }
}

int kr_expr_line(const ab_calc *c, const char *id, char *out, size_t cap)
{
    if (cap) out[0] = '\0';
    const ab_val *lv[4] = {&c->x, &c->y, &c->z, &c->t};
    const char *e[4];
    bool any = false;
    for (int i = 0; i < 4; i++) {
        e[i] = ab_is_sym(lv[i]) ? ab_expr_text(c, lv[i]) : NULL;
        any = any || e[i];
    }
    if (!any) return 0;
    int n = snprintf(out, cap, "EXPR\t%s\t%s\t%s\t%s\t%s\n", id, e[0] ? e[0] : "none", e[1] ? e[1] : "none",
                     e[2] ? e[2] : "none", e[3] ? e[3] : "none");
    return n < 0 || (size_t)n >= cap ? -1 : n;
}

int kr_report(const ab_calc *c, const screen_page *page, const char *id, char *out, size_t cap)
{
    char val[4][200], ans[200], shown[200];
    const ab_val *lv[4] = {&c->x, &c->y, &c->z, &c->t};
    for (int i = 0; i < 4; i++) level_text(lv[i], val[i], sizeof val[i]);
    level_text(&c->ans, ans, sizeof ans);
    /* The ALG line's history entry ▲ and ▼ show, else ANS. Since unit 090 the history is the page's ALG rows, the one
       shown by its serial (hist_row, 0 none), its value read without taking a slot (rows.h). */
    ab_val hv;
    static char htext[512];
    const ab_val *sv = &c->ans;
    if (c->hist_row && ab_rows_peek(c, c->hist_row, &hv, htext, sizeof htext)) sv = &hv;
    level_text(sv, shown, sizeof shown);
    int n = snprintf(out, cap, "X\t%s\t%s\t%s\nYL\t%s\t%s\t%s\nSTATUS\t%s\t%s\nVAL\t%s\t%s\t%s\t%s\t%s\n"
                     "ANS\t%s\t%s\t%s\n",
                     id, kr_kind(page->x.kind), page->x.text, id, kr_kind(page->y.kind), page->y.text,
                     id, page->status.text, id, val[0], val[1], val[2], val[3], id, ans, shown);
    if (n < 0 || (size_t)n >= cap) return -1;
    int g = kr_graph_line(page, id, out + n, cap - (size_t)n);
    if (g < 0) return -1;
    int d = kr_drawn_line(page, id, out + n + g, cap - (size_t)(n + g));
    if (d < 0) return -1;
    int e = kr_expr_line(c, id, out + n + g + d, cap - (size_t)(n + g + d));
    if (e < 0) return -1;
    /* Unit 096 (look A): the mark drawn before X's number on STU's home, kept apart from x's text (screen.h). */
    int at = n + g + d + e;
    int m = snprintf(out + at, cap - (size_t)at, "XMARK\t%s\t%s\n", id, page->xmark[0] ? page->xmark : "-");
    if (m < 0 || (size_t)m >= cap - (size_t)at) return -1;
    return at + m;
}
