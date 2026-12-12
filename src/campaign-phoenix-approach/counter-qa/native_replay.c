/* mGBA 0.10.5 native same-basename disk replay. Use disposable files only. */
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <mgba/core/core.h>
#include <mgba/gba/core.h>
#include <mgba/internal/gba/gba.h>
#include <mgba-util/configuration.h>
#include <mgba/core/log.h>

static color_t video[240*160];

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3 || (argc == 3 && strcmp(argv[2], "--flash1m"))) return 2;
    struct mCore *c = GBACoreCreate();
    if (!c || !c->init(c)) return 3;
    mCoreInitConfig(c, "sdl");
    if (argc == 3) {
        /* Supported config override. No emulator code or ROM identity changes. */
        ConfigurationSetValue(mCoreConfigGetOverrides(&c->config), "override.BLVJ", "savetype", "FLASH1M");
    }
    mCoreLoadForeignConfig(c, &c->config);
    struct mStandardLogger logger;
    mStandardLoggerInit(&logger);
    struct mLogFilter filter;
    mLogFilterInit(&filter);
    filter.defaultLevels = 0;
    logger.d.filter = &filter;
    mLogSetDefaultLogger(&logger.d);
    if (!mCoreLoadFile(c, argv[1]) || !mCoreAutoloadSave(c)) return 4;
    c->setVideoBuffer(c, video, 240);
    c->reset(c);
    struct GBA *gba = c->board;
    char line[768], file[512];
    unsigned n, k;
    setvbuf(stdout, NULL, _IOLBF, 0);
    puts("ready");
    while (fgets(line, sizeof(line), stdin)) {
        if (sscanf(line, "run %u %u", &n, &k) == 2 && n <= 120000 && k <= 1023) {
            c->setKeys(c, k);
            for (unsigned i = 0; i < n; ++i) c->runFrame(c);
            puts("ok run");
        } else if (sscanf(line, "shot %511s", file) == 1) {
            FILE *out = fopen(file, "wb");
            if (!out) return 5;
            fputs("P6\n240 160\n255\n", out);
            for (int i = 0; i < 240*160; ++i) {
                unsigned v = video[i];
                unsigned char rgb[3] = {v & 255, (v >> 8) & 255, (v >> 16) & 255};
                if (fwrite(rgb, sizeof(rgb), 1, out) != 1) return 6;
            }
            if (fclose(out)) return 6;
            puts("ok shot");
        } else if (!strncmp(line, "status", 6)) {
            printf("capacity=%zu xp=%" PRIu32 " active=%u return=%" PRIu32 " rtc_offset=%" PRId64 "\n",
                GBASavedataSize(&gba->memory.savedata), c->busRead32(c, 0x020389d0),
                c->busRead8(c, 0x020386ed), c->busRead32(c, 0x02038754),
                (int64_t)gba->memory.hw.rtc.offset);
        } else if (!strncmp(line, "quit", 4)) {
            break;
        } else {
            fputs("Unknown or invalid command\n", stderr);
            return 7;
        }
    }
    c->deinit(c);
    mLogSetDefaultLogger(NULL);
    mLogFilterDeinit(&filter);
    return 0;
}
