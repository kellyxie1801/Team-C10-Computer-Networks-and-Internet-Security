from struct import unpack


def inet_checksum(data: bytes) -> int:
    """
    Calculate the internet checksum for data. The internet checksum is the ones
    complement sum of the 16 bit segments in the data
    """
    # first calculate the twos complement sum
    twos_complement_sum: int = 0

    # let i be every second index into data
    for i in range(0, len(data), 2):
        word: int
        # convert 2 bytes from i as an unsigned 16 bit big-endian integer
        (word,) = unpack("!H", data[i : i + 2])
        # then add `word` to the twos complement sum
        twos_complement_sum += word

    # Then, convert the twos complement sum into ones complement by folding
    # around the carry
    ones_comp_sum = twos_complement_sum

    while ones_comp_sum >> 16:
        ones_comp_sum = (ones_comp_sum >> 16) + (ones_comp_sum & 0xFFFF)

    return ~ones_comp_sum & 0xFFFF
