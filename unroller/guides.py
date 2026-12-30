"""English guides for unroller.app/guides/. One guide per search intent; build.py renders them.

Text may contain [link text](/guides/slug/) links. Keep each guide answer-first and honest about
what Unroller does (swiping and the first 15 deletions are free, then deleting needs Pro).
"""

GUIDES_INDEX = {
    "title": "iPhone Photo Cleanup Guides | Unroller",
    "description": "Step-by-step guides for freeing up iPhone storage, finding large photos and videos, and cleaning up your camera roll without losing the pictures you love.",
    "h1": "Guides for cleaning up your iPhone photos",
    "intro": "Practical answers to the questions people ask when their iPhone storage fills up. Each guide starts with what the Photos app can do on its own.",
}

GUIDES = [
    {
        "slug": "iphone-storage-full-after-deleting-photos",
        "title": "iPhone Storage Full After Deleting Photos or Videos? 6 Fixes",
        "description": "Deleted photos and videos stay in Recently Deleted for 30 days and still use space. How to get storage back, and what to check if the number won't move.",
        "h1": "iPhone storage still full after deleting photos? Here's why and how to fix it",
        "card": "Deleted photos keep using space for 30 days. Six things to check when the storage number won't move.",
        "published": "2026-11-20",
        "modified": "2026-12-11",
        "intro": [
            "Deleted photos stay on your iPhone for 30 days in the Recently Deleted album, and they keep using storage the whole time. Empty that album first. If the number in Settings still doesn't move, the cause is usually iCloud Photos, a storage figure that hasn't refreshed yet, or something other than photos filling up the phone.",
        ],
        "sections": [
            {
                "h2": "1. Empty Recently Deleted",
                "paras": [
                    "When you delete a photo, iOS moves it to Recently Deleted so you can change your mind. The space only comes back when the 30 days run out or when you delete the items there yourself.",
                ],
                "steps": [
                    "Open the Photos app.",
                    "Tap Collections (Albums on older iOS versions) and scroll down to Utilities.",
                    "Open Recently Deleted and unlock it with Face ID or your passcode.",
                    "Tap Select and choose Delete All. On newer iOS versions it sits in the ⋯ menu.",
                ],
                "after": [
                    "The album is hidden when it is empty, so if you can't find it, there is nothing left to clear.",
                ],
            },
            {
                "h2": "2. Give the storage number time to update",
                "paras": [
                    "Settings > General > iPhone Storage is calculated in the background, and after a big cleanup it can lag behind by hours. A restart often makes iOS recalculate sooner. Check again after restarting before you try anything drastic.",
                ],
            },
            {
                "h2": "3. Let iCloud Photos finish syncing",
                "paras": [
                    "With iCloud Photos turned on, a deletion has to reach iCloud before it settles on every device. Until then, a photo you deleted can show up again because another device still has it. Scroll to the bottom of your library in the Photos app to see the sync status, and leave the iPhone on Wi-Fi and charging for a while so it can finish.",
                ],
            },
            {
                "h2": "4. Turn on Optimize iPhone Storage",
                "paras": [
                    "If you use iCloud Photos, Optimize iPhone Storage keeps smaller versions on the phone and the full originals in iCloud. Turn it on in Settings > your name > iCloud > Photos. It frees space gradually and needs some free space to work, so the Photos number won't drop the same day.",
                    "Don't turn iCloud Photos off to save space. iOS then offers to download every original to the phone, which needs more storage, not less. If you do switch it off, read the prompt carefully: Remove from iPhone deletes the local copies, while Download keeps full copies on the phone.",
                ],
                "cta": True,
            },
            {
                "h2": "5. Find out what is really using the space",
                "paras": [
                    "Settings > General > iPhone Storage lists everything by size. If Photos isn't near the top, deleting more pictures won't help much.",
                    "Messages is a common surprise, because every photo and video in your chats is stored there separately. Tap Messages in that list to review large attachments and old conversations. System Data covers caches and temporary files. You can't delete it directly, and its size changes on its own.",
                ],
            },
            {
                "h2": "6. Delete the files that make a difference",
                "paras": [
                    "If Photos really is the biggest item, a handful of videos usually outweighs hundreds of photos. One minute of 4K video at 60 fps takes about 400 MB in the default High Efficiency format, while a photo is a few megabytes. [Find your largest photos and videos](/guides/sort-iphone-photos-by-size/) first, delete what you don't need, then empty Recently Deleted again. Exact copies are another quick win: [merge duplicate photos](/guides/delete-duplicate-photos-iphone/) in the Photos app.",
                ],
            },
        ],
        "faq": [
            ("How long do deleted photos stay on my iPhone?",
             "They stay in the Recently Deleted album for 30 days, then iOS removes them for good. You can remove them sooner by deleting them from that album."),
            ("Why did photos I deleted come back?",
             "Usually iCloud Photos had not finished syncing the deletion, so another device or iCloud put the photo back. Let the sync finish on Wi-Fi, then delete the photo again if it is still there."),
        ],
        "related": ["sort-iphone-photos-by-size", "delete-duplicate-photos-iphone", "clean-up-camera-roll-fast"],
    },
    {
        "slug": "sort-iphone-photos-by-size",
        "group": "sort-by-size",
        "title": "How to Sort iPhone Photos & Videos by Size (4 Ways)",
        "description": "The Photos app can't sort by file size, but Apple's free Shortcuts app can. Four ways to find your largest iPhone photos and videos, with steps.",
        "h1": "How to sort iPhone photos and videos by size",
        "card": "The Photos app can't sort by file size. Four ways to find the photos and videos that take up the most space.",
        "published": "2026-11-20",
        "modified": "2026-12-29",
        "intro": [
            "The Photos app on iPhone can't sort your library by file size. Apple's free Shortcuts app can: a shortcut with three actions puts your largest photos and videos into an album, biggest first. You can also look for long videos in the Videos album, check the size of one file in its Info panel, or swipe through your 25 largest files in Unroller.",
        ],
        "sections": [
            {
                "h2": "Four ways to find large photos and videos",
                "table": {
                    "caption": "What each way can do, and where it stops",
                    "head": ["Way", "Works for", "What you get", "Limits"],
                    "rows": [
                        ["1. Shortcuts app", "Photos and videos", "An album sorted by file size", "A few minutes to set up; doesn't show the sizes"],
                        ["2. Videos album", "Videos only", "All videos with their length", "Length is only a hint, not a size sort"],
                        ["3. Info panel", "One photo or video", "The exact file size", "One item at a time"],
                        ["4. Unroller", "Photos and videos", "Your 25 largest files to swipe through", "Extra app; after 15 free deletions, deleting needs Pro"],
                    ],
                },
            },
            {
                "h2": "1. Sort photos and videos by size with Shortcuts",
                "paras": [
                    "Shortcuts is Apple's own automation app. The trick is to pass your photos to the Filter Files action, because Find Photos has no file size option. These steps were tested on iOS 27, and the wording can differ slightly on other versions.",
                ],
                "steps": [
                    "Open Shortcuts and tap + to create a shortcut. If you see a box that asks you to describe a shortcut, tap Edit.",
                    "Search for Find Photos and add it. Leave its settings as they are.",
                    "Search for Filter Files and add it below. It picks up the photos from the first action.",
                    "In Filter Files, set Sort by to File Size and Order to Biggest First. Turn on Limit and choose how many files you want, for example 25.",
                    "Search for Create Photo Album, add it and type a name such as Largest files.",
                    "Tap the play button and allow access to your photos if iOS asks. Then open the new album in Photos.",
                ],
                "figure": ("en-shortcut-largest-files.jpg", "Shortcut in the iPhone Shortcuts app: Find Photos, then Filter Files sorted by File Size with Biggest First, then Create Photo Album", "The finished shortcut: Find Photos, Filter Files by File Size, Create Photo Album."),
                "after": [
                    "Use a new album name every time you run it. In our test, the first run only linked the originals, but a second run with the same name added real copies of the files to the library and used more storage.",
                    "To clean up, delete the photo or video itself. Removing it from the album, or deleting the album, leaves the file in your library.",
                ],
            },
            {
                "h2": "2. Look for long videos in the Videos album",
                "paras": [
                    "Videos are usually where the storage goes. One minute of 4K video at 60 fps uses about 400 MB in the High Efficiency format, while a typical photo is a few megabytes. In Photos, tap Collections, scroll to Media Types and open Videos.",
                    "Each thumbnail shows the length of the clip. Start with the long ones, but don't rely on length alone: a short 4K clip can be larger than a long one in lower quality.",
                ],
            },
            {
                "h2": "3. Check the size of one photo or video",
                "steps": [
                    "Open the photo or video in the Photos app.",
                    "Swipe up, or tap the Info button (i).",
                    "Read the file size next to the resolution and camera details.",
                ],
                "after": [
                    "This is the quickest check for one suspicious file, and a good way to look up the exact size of an item in your sorted album.",
                ],
            },
            {
                "h2": "4. Swipe through your largest files in Unroller",
                "paras": [
                    "We make Unroller, so here is exactly what it does: the Largest Files category shows the 25 photos and videos that take up the most space, and you decide about them one by one. Swiping and your first 15 deletions are free. After that, deleting needs Unroller Pro.",
                ],
                "steps": [
                    "Open Unroller and allow access to your photos.",
                    "Tap Categories and choose Largest Files.",
                    "Swipe left on files you don't need and right on the ones you keep. The counter at the top shows how much space you have marked.",
                    "Review your selection and delete. The files move to Recently Deleted.",
                ],
                "figure": ("en-categories.jpg", "Unroller categories with the 25 largest items, labeled Big Size in this older version", "Largest Files was called Big Size when this screenshot was taken."),
                "cta": True,
            },
            {
                "h2": "How to sort only iPhone videos by size",
                "paras": [
                    "Use the shortcut from way 1 with one change. In the Find Photos action, tap Add Filter, change Album to Media Type and choose Video. Give the album a new name, such as Largest videos, and run it. The album then holds only videos, with the largest file first.",
                ],
            },
            {
                "h2": "How to sort iCloud photos by size",
                "paras": [
                    "With iCloud Photos turned on, the library in the Photos app is your iCloud library, and it has no size sort either. Shortcuts is the way to try here too. We tested it with photos stored on the iPhone. If Optimize iPhone Storage is on, many originals are only in iCloud, so check a few results in the Info panel before you rely on the order.",
                    "You can also do this on a Mac that uses the same iCloud Photos library. The Mac tutorial site MacMost showed the same recipe in March 2025: Find Photos, Filter Files by File Size, then create an album. It took about ten minutes for some 40,000 items there. With iCloud Photos on, the album also appears on your iPhone.",
                    "Keep two things in mind. A photo or video you delete from iCloud Photos is deleted on all your devices. And with Optimize iPhone Storage on, the phone may only hold a smaller version, so deleting a large original can free more space in iCloud than on the iPhone.",
                ],
            },
            {
                "h2": "What iPhone Storage and the Files app can't do",
                "paras": [
                    "Settings > General > iPhone Storage shows how much space Photos uses in total. It can also show recommendations for freeing up space, but Apple doesn't describe a list of your whole library by size there.",
                    "The Files app can sort by size, but only documents and videos saved in Files, for example in iCloud Drive or On My iPhone. It doesn't show your photo library.",
                ],
            },
            {
                "h2": "Before you delete the big ones",
                "paras": [
                    "Copy long videos you might want later to a Mac or an external drive first. Screen recordings are easy to forget, so [check them along with your screenshots](/guides/delete-all-screenshots-iphone/). Exact copies can be [merged in the Duplicates album](/guides/delete-duplicate-photos-iphone/).",
                    "Deleted files stay in Recently Deleted for 30 days and keep using space until you empty it. If the number still doesn't change, see [why iPhone storage stays full after deleting photos](/guides/iphone-storage-full-after-deleting-photos/).",
                ],
                "figure": ("en-delete.jpg", "Unroller with a photo swiped left and a counter for the space marked for deletion", "In Unroller, the counter shows how much space you have marked before you delete anything."),
            },
        ],
        "faq": [
            ("Can I sort photos by size in the iPhone Photos app?",
             "No. The Photos app has no sort by file size. You can see the size of one item in its Info panel, or use Apple's Shortcuts app to create an album with your largest files first."),
            ("How do I find large files on my iPhone that aren't photos?",
             "Open Settings > General > iPhone Storage. The list shows which apps use the most space, and tapping an app shows its details. For documents, open the Files app and sort the folder by size."),
            ("Can I see the total size of several selected photos on iPhone?",
             "The Info panel in Photos shows the size of one item at a time. In Unroller, the counter at the top shows how much space the photos you marked for deletion take up."),
            ("Does the Shortcuts album use extra storage?",
             "Not on the first run in our test on iOS 27, because the album only linked the originals. Running the shortcut again with the same album name added copies, so choose a new name for each run."),
            ("How do I make iPhone videos smaller in the future?",
             "Go to Settings > Camera > Formats and choose High Efficiency, which takes about half the space of Most Compatible. In Settings > Camera > Record Video, 1080p at 30 fps uses far less space than 4K at 60 fps."),
        ],
        "related": ["iphone-storage-full-after-deleting-photos", "delete-duplicate-photos-iphone", "clean-up-camera-roll-fast"],
    },
    {
        "slug": "clean-up-camera-roll-fast",
        "title": "How to Clean Up Your iPhone Camera Roll Fast",
        "description": "Clear screenshots, duplicates and big videos first, then swipe through the rest month by month. A practical order for cleaning up your iPhone camera roll.",
        "h1": "How to clean up your iPhone camera roll fast",
        "card": "Clear the bulk categories first, then go month by month. A practical order that keeps it from taking all weekend.",
        "published": "2026-11-20",
        "intro": [
            "The fastest way to clean up an iPhone camera roll is to clear the bulk categories first (screenshots, duplicates and large videos) and then go through the rest one month at a time, deciding photo by photo. Several short sessions work better than one long one, because you keep making good decisions instead of skipping everything.",
        ],
        "sections": [
            {
                "h2": "Before you start: check your backup and set a few rules",
                "paras": [
                    "Make sure the photos you care about exist somewhere else. With iCloud Photos turned on, remember that deleting on the iPhone deletes in iCloud too, so iCloud is not a backup of what you remove. A copy on a computer or an external drive is.",
                    "Then decide on a few rules so you don't think about every photo from scratch. Keep the best shot of a series and delete the rest. Delete blurry photos unless they're the only picture of a moment. Delete photos you took as notes, like receipts, parking spots or price tags, once you no longer need them. Rules like these turn most decisions into a one-second swipe.",
                ],
            },
            {
                "h2": "1. Delete screenshots in bulk",
                "paras": [
                    "Screenshots pile up faster than anything else, and most of them were only useful for a minute.",
                ],
                "steps": [
                    "In Photos, tap Collections and scroll to Media Types.",
                    "Open Screenshots and tap Select, then Select All.",
                    "Deselect the few you want to keep and tap the trash button.",
                ],
                "after": [
                    "Screen recordings and automatic cleanup are covered in [how to delete all screenshots on iPhone](/guides/delete-all-screenshots-iphone/).",
                ],
            },
            {
                "h2": "2. Merge duplicates",
                "paras": [
                    "Photos finds exact copies for you. Open Collections > Utilities > Duplicates and tap Merge. Photos keeps the best version and moves the extra copies to Recently Deleted. The Duplicates album only appears when Photos has found some. More detail in [how to delete duplicate photos on iPhone](/guides/delete-duplicate-photos-iphone/).",
                ],
            },
            {
                "h2": "3. Clear out the biggest videos",
                "paras": [
                    "A few long videos often take more space than your entire photo collection from a year. [Find your largest photos and videos](/guides/sort-iphone-photos-by-size/) and decide about those before anything else.",
                ],
            },
            {
                "h2": "4. Swipe through the rest month by month",
                "paras": [
                    "What's left are the photos that need a real decision: the twelve near-identical shots of a sunset, the blurry ones, the photos of a parking spot. Selecting them in a grid is slow and tiring. Seeing one photo at a time and deciding with a swipe is much quicker.",
                ],
                "steps": [
                    "Open Unroller and pick a month, starting with the most recent one.",
                    "Swipe left to delete and right to keep. Your choices go into a review list, nothing is deleted yet.",
                    "At the end of the month, check the list and delete the photos you marked.",
                    "Unroller crosses the month off and remembers where you stopped, so you can do one month a day.",
                ],
                "figure": ("en-keep.jpg", "Unroller with a photo swiped right to keep", "Swipe right to keep a photo, left to delete it."),
                "cta": True,
            },
            {
                "h2": "5. Empty Recently Deleted",
                "paras": [
                    "Everything you deleted sits in Recently Deleted for 30 days and still uses storage. When you're done, open Collections > Utilities > Recently Deleted and delete all. If your storage doesn't go down afterwards, read [why iPhone storage stays full after deleting photos](/guides/iphone-storage-full-after-deleting-photos/).",
                ],
            },
            {
                "h2": "Keep the camera roll from filling up again",
                "paras": [
                    "Delete screenshots right after you share them: tap the preview after taking one, tap Done (a check mark on newer iOS versions) and choose Delete Screenshot. In WhatsApp, turn off Settings > Chats > Save to Photos so every image from group chats doesn't land in your library. And when a new month starts, spend five minutes swiping through the last one.",
                ],
            },
        ],
        "faq": [
            ("Is it safe to clean up my camera roll with an app?",
             "Apps that use Apple's Photos framework delete through the same system as the Photos app, so deleted items go to Recently Deleted and stay recoverable for 30 days. Also check that the app processes photos on the device. Unroller never uploads your photos."),
            ("What should I delete first to free up the most space?",
             "Videos, because one long 4K video can be as big as hundreds of photos. After that, duplicates and screenshots, then everything else month by month."),
        ],
        "related": ["best-swipe-photo-cleaner-apps", "iphone-storage-full-after-deleting-photos", "sort-iphone-photos-by-size"],
    },
    {
        "slug": "delete-duplicate-photos-iphone",
        "group": "duplicates",
        "modified": "2026-12-30",
        "title": "How to Find and Delete Duplicate Photos on iPhone",
        "description": "Photos finds exact duplicates and merges them in a few taps. Here is how, why the Duplicates album can be missing, and how to handle similar shots.",
        "h1": "How to find and delete duplicate photos on iPhone",
        "card": "Merge exact copies with the built-in Duplicates album, and deal with the near-identical shots it misses.",
        "published": "2026-11-20",
        "intro": [
            "On iOS 16 and later, the Photos app finds duplicate photos for you. Open Collections, scroll to Utilities and tap Duplicates, then tap Merge on each pair or select them all and merge them at once. Photos keeps one copy with the best quality and moves the rest to Recently Deleted. It only catches photos that are identical or almost identical, so similar shots of the same moment need a second pass.",
        ],
        "sections": [
            {
                "h2": "Merge duplicates in the Photos app",
                "steps": [
                    "Open Photos and tap Collections (Albums on older iOS versions).",
                    "Scroll to Utilities and tap Duplicates.",
                    "Tap Merge next to a set, then confirm with Merge [number] Items.",
                    "To merge everything, tap Select, then Select All, then Merge at the bottom.",
                    "Open Recently Deleted and delete the extra copies to get the space back.",
                ],
                "after": [
                    "Merging is not the same as deleting one copy by hand. Photos combines the information from both items, like album membership and keywords, into the copy it keeps. With iCloud Photos turned on, the merge applies on all your devices.",
                ],
            },
            {
                "h2": "Why the Duplicates album is missing",
                "paras": [
                    "The Duplicates album only appears once Photos has indexed your library and found at least one duplicate. Indexing runs in the background while the iPhone is locked and connected to power, so after an update or a large import it can take a night or two. While it's still running, a status message shows at the bottom of your library.",
                    "If the album never appears, Photos hasn't found anything that counts as a duplicate. Its rules are strict on purpose: it looks for the same image, sometimes in a different resolution or format, not for two photos that just look alike.",
                ],
            },
            {
                "h2": "Clean up similar photos the built-in tool misses",
                "paras": [
                    "Most of the clutter isn't exact copies. It's the eight shots you took to get one good group photo, or the same sunset from slightly different angles. Photos treats those as different pictures and leaves them alone.",
                    "Unroller, our own app, has two tools for this: Duplicate Finder looks for identical photos, and Similar Photos groups shots taken moments apart that show the same thing, so you can compare them and keep only the best one. Both check photos, not videos.",
                ],
                "steps": [
                    "Open Unroller and tap Tools.",
                    "Open Similar Photos, or Duplicate Finder for identical copies, and wait for the scan to finish.",
                    "Go through the groups and choose which photos to delete.",
                    "Confirm the deletion. The photos go to Recently Deleted for 30 days.",
                ],
                "after": [
                    "Scanning is free, and so are your first 15 deletions in the app. After that, deleting needs Unroller Pro. For exact copies, the free tool in Photos is enough.",
                ],
                "cta": True,
            },
            {
                "h2": "Bursts and Live Photos",
                "paras": [
                    "Burst photos sit in one stack that looks like a single picture. Open Collections > Media Types > Bursts, open a burst, tap Select, pick the frames you want and tap Done, then choose Keep Only Favorites. Live Photos aren't duplicates, but each one stores a short video next to the photo, so they take roughly twice the space of a normal photo. To see which files weigh the most, [sort your photos and videos by size](/guides/sort-iphone-photos-by-size/).",
                    "When you're done, empty Recently Deleted. If the storage number doesn't change, read [why iPhone storage stays full after deleting photos](/guides/iphone-storage-full-after-deleting-photos/).",
                ],
            },
        ],
        "faq": [
            ("Does merging duplicates on iPhone lose any photos?",
             "No. Photos keeps the highest-quality version and combines the details of both copies into it. The extra copies go to Recently Deleted, where you can restore them for 30 days. As with any large cleanup, keep a backup before merging hundreds of items."),
            ("Why doesn't my iPhone find all my duplicates?",
             "The built-in tool only flags identical or nearly identical images. Similar photos taken a second apart count as different pictures. For those you need to compare them yourself or use an app that groups similar shots."),
        ],
        "related": ["clean-up-camera-roll-fast", "delete-all-screenshots-iphone", "gemini-photos-alternatives"],
    },
    {
        "slug": "delete-all-screenshots-iphone",
        "title": "How to Delete All Screenshots on iPhone at Once",
        "description": "Open the Screenshots album, Select All and delete. Plus how to keep the few you need, clear screen recordings and stop screenshots piling up again.",
        "h1": "How to delete all screenshots on iPhone at once",
        "card": "Clear the Screenshots album in a few taps, keep the ones you still need and stop new ones from piling up.",
        "published": "2026-11-20",
        "intro": [
            "To delete all screenshots on iPhone at once, open Photos, go to Collections > Media Types > Screenshots, tap Select, then Select All, and tap the trash button. Then empty Recently Deleted, because deleted screenshots keep using storage there for 30 days.",
        ],
        "sections": [
            {
                "h2": "Delete every screenshot in a few taps",
                "steps": [
                    "Open the Photos app and tap Collections (Albums on older iOS versions).",
                    "Scroll to Media Types and tap Screenshots.",
                    "Tap Select, then Select All.",
                    "Tap the trash button and confirm.",
                    "Open Collections > Utilities > Recently Deleted and delete them there too.",
                ],
                "after": [
                    "If you have thousands of screenshots, Photos can take a moment to select them all. Wait until the counter at the top stops before you tap the trash button.",
                ],
            },
            {
                "h2": "Keep the screenshots you still need",
                "paras": [
                    "Boarding passes, receipts and confirmation codes are easy to delete by accident. The quick way: before you select everything, mark the few you want to keep as favorites. Then Select All, scroll through and deselect the ones with a heart. Or simply deselect them one by one.",
                    "If you want to decide about each screenshot, swiping is faster than tapping through a grid. In Unroller, open Categories and pick Screenshots, then swipe left to delete and right to keep.",
                ],
                "figure": ("en-delete.jpg", "Unroller with a photo swiped left to delete", "Swipe left to mark a screenshot for deletion, right to keep it."),
                "cta": True,
            },
            {
                "h2": "Don't forget screen recordings",
                "paras": [
                    "Screen recordings live in their own album under Media Types, and they are much larger than screenshots. A few minutes of recording can take hundreds of megabytes. Clear them the same way: open Screen Recordings, tap Select, then Select All, and delete. If you want to start with the biggest ones, [sort your videos by size](/guides/sort-iphone-photos-by-size/) first.",
                ],
            },
            {
                "h2": "Find screenshots that aren't in the Screenshots album",
                "paras": [
                    "The Screenshots album only holds screenshots you took on this iPhone. Screenshots that friends sent you in WhatsApp or Messages and that you saved count as normal photos, so they hide in your library between everything else. The same goes for screenshots from an old phone that came over through a computer import.",
                    "Searching helps here. Type a word you remember from the screenshot into the Photos search, like a shop name or \"receipt\", and Photos finds pictures that contain that text. Going through your library month by month catches the rest, because screenshots are easy to spot when you see one picture at a time.",
                ],
            },
            {
                "h2": "Delete old screenshots automatically",
                "paras": [
                    "The Shortcuts app can clean up for you. Create a shortcut with a Find Photos action filtered to Is a Screenshot and a creation date older than 30 days, followed by a Delete Photos action. Run it from a personal automation once a week.",
                    "Two limits: iOS asks you to confirm before Shortcuts deletes photos, so it isn't fully hands-free. And screenshots that someone sent you and you saved don't count as screenshots, so the filter skips them.",
                ],
            },
            {
                "h2": "Stop screenshots from piling up",
                "paras": [
                    "Delete a screenshot right after you've used it: tap the preview after taking it, tap Done (a check mark on newer iOS versions) and choose Delete Screenshot. You can also choose Save to Files for screenshots you want to keep but not see in your photo library.",
                    "For the rest of your camera roll, see [how to clean up your camera roll fast](/guides/clean-up-camera-roll-fast/).",
                ],
            },
        ],
        "faq": [
            ("Does deleting screenshots free up space on iPhone?",
             "Yes, once you also delete them from Recently Deleted. A single screenshot is small, but thousands of them add up, and screen recordings take much more space."),
            ("Can I stop my iPhone from saving screenshots to Photos?",
             "There is no setting that keeps screenshots out of Photos entirely. After taking one, you can tap the preview, tap Done and choose Save to Files or Delete Screenshot instead of saving it to your library."),
        ],
        "related": ["clean-up-camera-roll-fast", "delete-duplicate-photos-iphone"],
    },
]
