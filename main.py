# Entry for "Your Houseplant Writes Your Performance
# Review" on make.fun.
#
# Exactly one line, in real appraisal language: a
# plant scoring its owner on watering and on the
# yellowing leaves it kept filing as feedback. The
# corporate verdict scale does the comedy, and the
# last image turns neglect into paperwork, a
# resignation letter the owner still has not read.
# Specific, dry, and it stands alone with no setup.
# Revised once: appraisal scale kept in one line.
import os

ENTRY = (
    "Review: exceeds expectations at apologising, "
    "meets expectations at watering monthly, needs "
    "improvement on noticing yellow leaves before "
    "they read as a resignation letter."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
