
import hashlib
import math


# 1. Bloom Filter
class BloomFilter:

    def __init__(self, expected_items, false_positive_rate):

        # Calculate the required number of bits
        self.size = math.ceil(
            -expected_items * math.log(false_positive_rate)
            / (math.log(2) ** 2)
        )

        # Calculate the number of hash functions
        self.hash_count = round(
            (self.size / expected_items) * math.log(2)
        )

        # Create an array filled with zeros
        self.bits = [0] * self.size

    # 2. Generate hash positions
    def get_positions(self, item):

        positions = []

        for i in range(self.hash_count):

            text = str(i) + item

            hash_value = hashlib.sha256(
                text.encode()
            ).hexdigest()

            position = int(hash_value, 16) % self.size

            positions.append(position)

        return positions

    # 3. Insert an address
    def add(self, item):

        positions = self.get_positions(item)

        for position in positions:

            self.bits[position] = 1

    # 4. Check an address
    def contains(self, item):

        positions = self.get_positions(item)

        for position in positions:

            if self.bits[position] == 0:
                return False

        return True


# 5. Test the Bloom Filter
def experiment():

    bloom = BloomFilter(
        expected_items=1000,
        false_positive_rate=0.01
    )

    addresses = [
        "Skikda Centre",
        "El Khroub",
        "Constantine Centre",
        "Annaba Centre"
    ]

    # Insert addresses
    for address in addresses:

        bloom.add(address)

    print("BLOOM FILTER")
    print("------------")

    # Check existing addresses
    print(
        "Skikda Centre:",
        bloom.contains("Skikda Centre")
    )

    # Check an address that was not inserted
    print(
        "Algiers Centre:",
        bloom.contains("Algiers Centre")
    )

    print("Number of bits:", bloom.size)
    print("Number of hash functions:", bloom.hash_count)


if __name__ == "__main__":
    experiment()
