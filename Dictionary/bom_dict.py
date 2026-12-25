def build_scripture_dict(bom_text):
    """
    Build a dictionary of all scripture keyed by ''<book> <chapteer>:<verse>.

    Parameters:
        bom_text: A string containing the full text of the scriptures.

    Returns:
        A dictionary where each key is a reference like '1 Nephi 1:1' or 
        'Enos:1:15' and each value is the verse text string.
    """
    scriptures = {}
    current_book = ""
    current_ref = ""

    book_banners = {
        "THE FIRST BOOK OF NEPHI": "1 Nephi",
        "THE SECOND BOOK OF NEPHI": "2 Nephi",
        "THE BOOK OF JACOB": "Jacob",
        "THE BOOK OF ENOS": "Enos",
        "THE BOOK OF JAROM": "Jarom",
        "THE BOOK OF OMNI": "Omni",
        "THE WORDS OF MORMON": "Words of Mormon",
        "THE BOOK OF MOSIAH": "Mosiah",
        "THE BOOK OF ALMA": "Alma",
        "THE BOOK OF HELAMAN": "Helaman",
        "THIRD BOOK OF NEPHI": "3 Nephi",
        "FOURTH BOOK OF NEPHI": "4 Nephi",
        "THE BOOK OF MORMON": "Mormon",
        "THE BOOK OF ETHER": "Ether",
        "THE BOOK OF MORONI": "Moroni",
    }

    lines = bom_text.split("\n")
    for raw_line in lines:
        line = raw_line.strip()

        # Book checker
        if line in book_banners:
            current_book = book_banners[line]
            current_ref = ""
            continue

        # Chapter header checker like "1 Nephi Chapter 1"
        if " Chapter " in line:
            parts = line.rsplit(" Chapter ", 1)
            current_book = parts[0].strip()
            current_ref = ""
            continue

        # <chapter>:<verse> line checker
        if " " in line:
            first_piece, rest_of_line = line.split(" ", 1)
            chapter_verse_parts = first_piece.split(":")
            if len(chapter_verse_parts) == 2:
                current_ref = f"{current_book} {first_piece}"
                scriptures[current_ref] = rest_of_line.strip()
                continue

    return scriptures


def find_matching_citations(search_phrase, scriptures):
    """
    Find all scripture citations matching a case-sensitive phrase or '&' / '|' query.

    Parameters:
        search_phrase: A string entered by the user to search for.
        scriptures: A dictionary mapping scripture citations to verse text.

    Returns:
        A list of matching scripture citation strings.
    """
    matches = []

    if search_phrase == "":
        return matches

    if "&" in search_phrase:
        parts = search_phrase.split("&", 1)
        left_term = parts[0].strip()
        right_term = parts[1].strip()
        if left_term == "" or right_term == "":
            # Error when missing a term on either side of "&"
            print("Error: Missing search term around '&'")
            return None

        for ref in scriptures:
            if left_term in scriptures[ref] and right_term in scriptures[ref]:
                matches.append(ref)
        return matches

    elif "|" in search_phrase:
        parts = search_phrase.split("|", 1)
        left_term = parts[0].strip()
        right_term = parts[1].strip()
        if left_term == "" or right_term == "":
            # Error when missing a term on either side of "|"
            print("Error: Missing search term around '|'")
            return None

        for ref in scriptures:
            if left_term in scriptures[ref] or right_term in scriptures[ref]:
                matches.append(ref)
        return matches

    else:
        # General searches, without "&" or "|"
        for ref in scriptures:
            if search_phrase in scriptures[ref]:
                matches.append(ref)

    return matches


def display_hit(index, hits, scriptures):
    """
    Display the hit number, citation, and verse text for a sing search hit.

    Parameters:
        index: Integer index of the current hit in the hits list.
        hits: List of matching scripture citation strings.
        scriptures: Dictionary mapping scripture citations to verse text.

    Returns:
        None.
    """
    citation = hits[index]
    # Hits counter and where the matching phrase found.
    print(f"\nHit {index + 1} of {len(hits)} — {citation}")
    print(scriptures[citation])  # Scripture verse


def prompt_next_action(current_index, total_hits):
    """
    Prompt the user for the next action without requiring Shift or case matching.

    Parameters:
        current_index: Integer of the currently displayed hit.
        total_hits: Integer count of total hits in the current search.

    Returns:
    A tuple of (action, next_index) where action is '<', '>', 'n', or 'x' and next_index is the updated hit index.
    """
    prev_keys = ("<", ",")
    next_keys = (">", ".")

    while True:
        choice = input(
            "\nEnter '<' (or ','), '>' (or '.'), 'n', or 'x': ").strip().lower()

        if choice in prev_keys:
            if current_index == 0:
                next_index = total_hits - 1
            else:
                next_index = current_index - 1
            return ("<", next_index)

        elif choice in next_keys:
            if current_index == total_hits - 1:
                next_index = 0
            else:
                next_index = current_index + 1
            return (">", next_index)

        elif choice == "n":
            return ("n", current_index)

        elif choice == "x":
            return ("x", current_index)

        else:
            print("Invalid input. Please try again.")


def run_search_session(scriptures):
    """
    Run building list of matching citations through loop navigation for a single search phrase.

    Parameters:
        Boolean: True if the user wants to exit ('x'), False if starting a new search.
    """

    search_phrase = input("\nEnter a search name or phrase (or 'x' to exit): ")
    if search_phrase.strip().lower() == "x":
        return True

    # Build list of matching citations
    hits = find_matching_citations(search_phrase, scriptures)

    # Displays number of hits
    if hits is None:
        return False

    if len(hits) == 0:
        print("No hits found.")
        return False

    print(f"\nNumber of hits: {len(hits)}")

    # Display first hit
    current_index = 0
    display_hit(current_index, hits, scriptures)

    # Navigation until new search 'n' or exit 'x'
    while True:
        action, current_index = prompt_next_action(current_index, len(hits))
        if action == "<" or action == ">":
            display_hit(current_index, hits, scriptures)
        elif action == "n":
            return False
        elif action == "x":
            return True


def main(bom_text):
    """
    Build the scripture dictionary and repeat searches until 'x' or 'X' is entered.

    Parameters:
        bom_text: String containing the full text of the scriptures.

    Returns:
        None.
    """
    scriptures = build_scripture_dict(bom_text)

    while True:
        done = run_search_session(scriptures)
        if done:
            print("Goodbye!")
            break


file = open("BoMScriptures.txt", "r", encoding="utf-8")
bom_data = file.read()
file.close()
main(bom_data)
