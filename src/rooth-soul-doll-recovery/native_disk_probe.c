/*
 * Native mGBA 0.10.5 disk loader harness. Matching .sav is attached before
 * reset using the desktop frontend's mCoreAutoloadSave entry point.
 * Run on copies only. No raw memory injection, states, or delayed imports.
 */
#include <mgba/core/core.h>
#include <mgba/gba/core.h>
#include <mgba/internal/gba/gba.h>
#include <inttypes.h>
#include <assert.h>

static void run(struct mCore *c, unsigned n, unsigned key) {
    c->setKeys(c,key);
    while(n--) c->runFrame(c);
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    struct mCore *c = GBACoreCreate();
    if (!c || !c->init(c)) return 3;
    mCoreInitConfig(c,"sdl");  /* No external config file loaded. */
    if (!mCoreLoadFile(c,argv[1])) return 4;
    if (!mCoreAutoloadSave(c)) return 5;
    color_t video[240*160] = {0};
    c->setVideoBuffer(c,video,240);
    c->reset(c);
    struct GBA *gba=c->board;
    printf("capacity reset %zu\n",GBASavedataSize(&gba->memory.savedata));
    run(c,375,0);
    printf("capacity after game startup %zu\n",GBASavedataSize(&gba->memory.savedata));
    run(c,15,0x008);   /* Start */
    run(c,260,0);
    run(c,15,0x008);   /* Start */
    run(c,185,0);
    run(c,8,1);       /* A: Continue */
    run(c,412,0);
    printf("xp=%" PRIu32 ", active_quest=%u, return_time=%" PRIu32 "\n",
           c->busRead32(c,0x020389d0),c->busRead8(c,0x020386ed),
           c->busRead32(c,0x02038754));
    c->deinit(c);
    return 0;
}
