# How to sort iPhone photos and videos by size

By Mohamed Makled, developer of Unroller. Updated 2026-12-29.

The Photos app on iPhone can't sort your library by file size. Apple's free Shortcuts app can: a shortcut with three actions puts your largest photos and videos into an album, biggest first. You can also look for long videos in the Videos album, check the size of one file in its Info panel, or swipe through your 25 largest files in Unroller.

## Four ways to find large photos and videos

| Way | Works for | What you get | Limits |
|---|---|---|---|
| 1. Shortcuts app | Photos and videos | An album sorted by file size | A few minutes to set up; doesn't show the sizes |
| 2. Videos album | Videos only | All videos with their length | Length is only a hint, not a size sort |
| 3. Info panel | One photo or video | The exact file size | One item at a time |
| 4. Unroller | Photos and videos | Your 25 largest files to swipe through | Extra app; after 15 free deletions, deleting needs Pro |

*What each way can do, and where it stops*

## 1. Sort photos and videos by size with Shortcuts

Shortcuts is Apple's own automation app. The trick is to pass your photos to the Filter Files action, because Find Photos has no file size option. These steps were tested on iOS 27, and the wording can differ slightly on other versions.

1. Open Shortcuts and tap + to create a shortcut. If you see a box that asks you to describe a shortcut, tap Edit.
2. Search for Find Photos and add it. Leave its settings as they are.
3. Search for Filter Files and add it below. It picks up the photos from the first action.
4. In Filter Files, set Sort by to File Size and Order to Biggest First. Turn on Limit and choose how many files you want, for example 25.
5. Search for Create Photo Album, add it and type a name such as Largest files.
6. Tap the play button and allow access to your photos if iOS asks. Then open the new album in Photos.

![Shortcut in the iPhone Shortcuts app: Find Photos, then Filter Files sorted by File Size with Biggest First, then Create Photo Album](https://unroller.app/unroller/assets/en-shortcut-largest-files.jpg)

*The finished shortcut: Find Photos, Filter Files by File Size, Create Photo Album.*

Use a new album name every time you run it. In our test, the first run only linked the originals, but a second run with the same name added real copies of the files to the library and used more storage.

To clean up, delete the photo or video itself. Removing it from the album, or deleting the album, leaves the file in your library.

## 2. Look for long videos in the Videos album

Videos are usually where the storage goes. One minute of 4K video at 60 fps uses about 400 MB in the High Efficiency format, while a typical photo is a few megabytes. In Photos, tap Collections, scroll to Media Types and open Videos.

Each thumbnail shows the length of the clip. Start with the long ones, but don't rely on length alone: a short 4K clip can be larger than a long one in lower quality.

## 3. Check the size of one photo or video

1. Open the photo or video in the Photos app.
2. Swipe up, or tap the Info button (i).
3. Read the file size next to the resolution and camera details.

This is the quickest check for one suspicious file, and a good way to look up the exact size of an item in your sorted album.

## 4. Swipe through your largest files in Unroller

We make Unroller, so here is exactly what it does: the Largest Files category shows the 25 photos and videos that take up the most space, and you decide about them one by one. Swiping and your first 15 deletions are free. After that, deleting needs Unroller Pro.

1. Open Unroller and allow access to your photos.
2. Tap Categories and choose Largest Files.
3. Swipe left on files you don't need and right on the ones you keep. The counter at the top shows how much space you have marked.
4. Review your selection and delete. The files move to Recently Deleted.

![Unroller categories with the 25 largest items, labeled Big Size in this older version](https://unroller.app/unroller/assets/en-categories.jpg)

*Largest Files was called Big Size when this screenshot was taken.*

**Unroller** shows your photos one at a time. Swipe left to delete, right to keep, and work through your library month by month. Swiping and your first 15 deletions are free; after that, deleting needs Unroller Pro. [Download on the App Store](https://apps.apple.com/app/apple-store/id6739699580?pt=127515296&ct=md-sort-iphone-photos-by-size&mt=8)

## How to sort only iPhone videos by size

Use the shortcut from way 1 with one change. In the Find Photos action, tap Add Filter, change Album to Media Type and choose Video. Give the album a new name, such as Largest videos, and run it. The album then holds only videos, with the largest file first.

## How to sort iCloud photos by size

With iCloud Photos turned on, the library in the Photos app is your iCloud library, and it has no size sort either. Shortcuts is the way to try here too. We tested it with photos stored on the iPhone. If Optimize iPhone Storage is on, many originals are only in iCloud, so check a few results in the Info panel before you rely on the order.

You can also do this on a Mac that uses the same iCloud Photos library. The Mac tutorial site MacMost showed the same recipe in March 2025: Find Photos, Filter Files by File Size, then create an album. It took about ten minutes for some 40,000 items there. With iCloud Photos on, the album also appears on your iPhone.

Keep two things in mind. A photo or video you delete from iCloud Photos is deleted on all your devices. And with Optimize iPhone Storage on, the phone may only hold a smaller version, so deleting a large original can free more space in iCloud than on the iPhone.

## What iPhone Storage and the Files app can't do

Settings > General > iPhone Storage shows how much space Photos uses in total. It can also show recommendations for freeing up space, but Apple doesn't describe a list of your whole library by size there.

The Files app can sort by size, but only documents and videos saved in Files, for example in iCloud Drive or On My iPhone. It doesn't show your photo library.

## Before you delete the big ones

Copy long videos you might want later to a Mac or an external drive first. Screen recordings are easy to forget, so [check them along with your screenshots](https://unroller.app/guides/delete-all-screenshots-iphone/). Exact copies can be [merged in the Duplicates album](https://unroller.app/guides/delete-duplicate-photos-iphone/).

Deleted files stay in Recently Deleted for 30 days and keep using space until you empty it. If the number still doesn't change, see [why iPhone storage stays full after deleting photos](https://unroller.app/guides/iphone-storage-full-after-deleting-photos/).

![Unroller with a photo swiped left and a counter for the space marked for deletion](https://unroller.app/unroller/assets/en-delete.jpg)

*In Unroller, the counter shows how much space you have marked before you delete anything.*

## Questions

### Can I sort photos by size in the iPhone Photos app?

No. The Photos app has no sort by file size. You can see the size of one item in its Info panel, or use Apple's Shortcuts app to create an album with your largest files first.

### How do I find large files on my iPhone that aren't photos?

Open Settings > General > iPhone Storage. The list shows which apps use the most space, and tapping an app shows its details. For documents, open the Files app and sort the folder by size.

### Can I see the total size of several selected photos on iPhone?

The Info panel in Photos shows the size of one item at a time. In Unroller, the counter at the top shows how much space the photos you marked for deletion take up.

### Does the Shortcuts album use extra storage?

Not on the first run in our test on iOS 27, because the album only linked the originals. Running the shortcut again with the same album name added copies, so choose a new name for each run.

### How do I make iPhone videos smaller in the future?

Go to Settings > Camera > Formats and choose High Efficiency, which takes about half the space of Most Compatible. In Settings > Camera > Record Video, 1080p at 30 fps uses far less space than 4K at 60 fps.

## Related

- [iPhone storage still full after deleting photos? Here's why and how to fix it](https://unroller.app/guides/iphone-storage-full-after-deleting-photos/)
- [How to find and delete duplicate photos on iPhone](https://unroller.app/guides/delete-duplicate-photos-iphone/)
- [How to clean up your iPhone camera roll fast](https://unroller.app/guides/clean-up-camera-roll-fast/)
