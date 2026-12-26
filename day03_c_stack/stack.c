/* Day 3 - C: a dynamic array stack, used to check balanced brackets. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { char *data; size_t len, cap; } Stack;

static void push(Stack *s, char c) {
    if (s->len == s->cap) {
        s->cap = s->cap ? s->cap * 2 : 8;
        s->data = realloc(s->data, s->cap);
        if (!s->data) { perror("realloc"); exit(1); }
    }
    s->data[s->len++] = c;
}
static int pop(Stack *s, char *out) {
    if (!s->len) return 0;
    *out = s->data[--s->len];
    return 1;
}

int balanced(const char *str) {
    Stack s = {0};
    int ok = 1;
    for (; *str && ok; str++) {
        char c = *str, top;
        if (c == '(' || c == '[' || c == '{') push(&s, c);
        else if (c == ')' || c == ']' || c == '}') {
            ok = pop(&s, &top) &&
                 ((c == ')' && top == '(') || (c == ']' && top == '[') || (c == '}' && top == '{'));
        }
    }
    ok = ok && s.len == 0;
    free(s.data);
    return ok;
}

int main(void) {
    const char *cases[] = {"()[]{}", "([{}])", "(]", "((", "", "{[()()]}"};
    const int expect[]  = {1, 1, 0, 0, 1, 1};
    for (size_t i = 0; i < sizeof cases / sizeof *cases; i++) {
        int got = balanced(cases[i]);
        printf("%-10s -> %s\n", cases[i][0] ? cases[i] : "(empty)", got ? "balanced" : "not balanced");
        if (got != expect[i]) { puts("FAIL"); return 1; }
    }
    puts("Day 3: all tests passed");
    return 0;
}
