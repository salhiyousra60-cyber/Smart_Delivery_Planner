
import csv
import re


def normalize_address(address):
    """Normalize an address before comparing it."""

    address = address.lower().strip()
    address = re.sub(r"[^\w\s]", " ", address)
    address = re.sub(r"\s+", " ", address)

    return address.strip()


def levenshtein_distance(source, target):
    """
    Calculate Levenshtein edit distance.

    Operations:
        - Insert
        - Delete
        - Substitute
    """
    m = len(source)
    n = len(target)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if source[i - 1] == target[j - 1]:
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,       # Deletion
                dp[i][j - 1] + 1,       # Insertion
                dp[i - 1][j - 1] + cost  # Substitution
            )

    return dp[m][n]


def levenshtein_alignment(source, target):
    """
    Calculate edit distance and reconstruct an alignment.

    Returns:
        distance, alignment

    Alignment entries:
        (source_character, target_character, operation)
    """
    m = len(source)
    n = len(target)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if source[i - 1] == target[j - 1] else 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

    # Backtrack to reconstruct the alignment.
    alignment = []
    i, j = m, n

    while i > 0 or j > 0:

        if (
            i > 0 and j > 0
            and source[i - 1] == target[j - 1]
            and dp[i][j] == dp[i - 1][j - 1]
        ):
            alignment.append((
                source[i - 1],
                target[j - 1],
                "match"
            ))
            i -= 1
            j -= 1

        elif (
            i > 0 and j > 0
            and dp[i][j] == dp[i - 1][j - 1] + 1
        ):
            alignment.append((
                source[i - 1],
                target[j - 1],
                "substitution"
            ))
            i -= 1
            j -= 1

        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            alignment.append((
                source[i - 1],
                "-",
                "deletion"
            ))
            i -= 1

        else:
            alignment.append((
                "-",
                target[j - 1],
                "insertion"
            ))
            j -= 1

    alignment.reverse()

    return dp[m][n], alignment


def find_duplicate_addresses(addresses, threshold=2):
    """
    Find potentially duplicated addresses.

    Addresses with edit distance <= threshold are flagged.
    Returns a list of pairs and their distances.
    """
    normalized = [
        normalize_address(address)
        for address in addresses
    ]

    duplicates = []

    for i in range(len(normalized)):
        for j in range(i + 1, len(normalized)):

            distance = levenshtein_distance(
                normalized[i],
                normalized[j]
            )

            if distance <= threshold:
                duplicates.append({
                    "address_1": addresses[i],
                    "address_2": addresses[j],
                    "distance": distance
                })

    return duplicates


def load_addresses_from_csv(file_path, column_name="address"):
    """Load addresses from a CSV file."""

    addresses = []

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if column_name not in (reader.fieldnames or []):
            raise ValueError(
                f"CSV file must contain a '{column_name}' column."
            )

        for row in reader:
            address = row[column_name].strip()

            if address:
                addresses.append(address)

    return addresses
