"""
A houseplant, given a clipboard, would not write poetry.
It would write an appraisal, because neglect feels different
when it is documented in the passive voice of management.
So this entry borrows the safest phrase in corporate life,
"meets expectations", and immediately undermines it with a
score that tells the real story of the working relationship.
The grievances need to be botanical and specific: watering
that only happens after visible suffering, a windowsill chosen
for the human's aesthetic rather than the plant's survival,
and leaves that yellowed while the owner was away enjoying
themselves somewhere with better light. The verdict then
lands as a career consequence, because a promotion denied
hurts more, and funnier, than a simple complaint about thirst.
One sentence, filed annually, signed in chlorophyll.
"""

import os

# The review itself. Every clause is a small performance
# category: hydration, placement, absence management, and
# finally the promotion decision the owner actually wanted.
ENTRY = (
    "Rating: Meets Expectations (2/5). Areas for development: "
    "reactive watering, aspirational light placement, and four "
    "leaves yellowed during your absence; promotion deferred to Q3."
)


def choose_destination():
    """Prefer the contest output folder, fall back to local."""
    # The judging harness mounts a writable /output directory.
    # When a human runs this at home, that folder usually does
    # not exist, so writing beside the script is friendlier.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the single-line review and echo it to stdout."""
    destination = choose_destination()
    # One line means one line: no trailing newline games, no
    # second sentence sneaking in through a stray line break.
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
