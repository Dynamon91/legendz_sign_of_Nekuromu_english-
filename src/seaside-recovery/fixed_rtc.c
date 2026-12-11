#include <time.h>
#include <stdlib.h>
time_t time(time_t *dest) {
    const char *s = getenv("QUEST_TEST_EPOCH");
    time_t now = s ? (time_t)strtoll(s, 0, 10) : 1797111200;
    if (dest) *dest = now;
    return now;
}
