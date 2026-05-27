import os
import sys
import marshal
import array
import heapq
from collections import Counter

try:
    import cPickle as pickle
except:
    import pickle


# each node in the tree stores a character, how often it shows up, and its left/right kids
class HuffmanNode:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char  # None if its an internal node, actual char if its a leaf
        self.freq = freq  # how many times this char appears in the message
        self.left = left
        self.right = right

    # lets heapq compare nodes by frequency so the rarest ones bubble to the top
    def __lt__(self, other):
        return self.freq < other.freq


def build_tree(msg):
    # count how many times each character appears
    freq = Counter(msg)

    # edge case: if theres only one unique char, make a tiny tree manually
    if len(freq) == 1:
        char = next(iter(freq))
        root = HuffmanNode(None, freq[char],
                           left=HuffmanNode(char, freq[char]),
                           right=None)
        return root

    # make one leaf node per unique character and throw them all in a min-heap
    heap = [HuffmanNode(char, count) for char, count in freq.items()]
    heapq.heapify(heap)  # rearranges the list so the lowest freq is always first

    # keep grabbing the two rarest nodes and merging them into one parent node
    while len(heap) > 1:
        left = heapq.heappop(heap)   # rarest node
        right = heapq.heappop(heap)  # second rarest node
        merged = HuffmanNode(None, left.freq + right.freq, left, right)  # new parent
        heapq.heappush(heap, merged) # put the merged node back in the heap

    # whatever is left is the root of the full tree
    return heap[0]


def build_codes(node, prefix="", table=None):
    # table maps each character to its binary code string like 'a' -> '010'
    if table is None:
        table = {}

    if node is None:
        return table

    if node.char is not None:
        # leaf node, so we found a real character - save its code
        table[node.char] = prefix if prefix else "0"  # fallback if tree is just one node
    else:
        # internal node, keep walking left (add '0') and right (add '1')
        build_codes(node.left,  prefix + "0", table)
        build_codes(node.right, prefix + "1", table)

    return table


def code(msg):
    # build the tree and get the char -> binary string lookup table
    tree = build_tree(msg)
    table = build_codes(tree)

    # swap each character in the message for its huffman code and glue them together
    bitstring = "".join(table[c] for c in msg)
    return bitstring, tree


def decode(msg, decoderRing):
    root = decoderRing
    node = root  # start at the top of the tree
    result = []

    for bit in msg:
        # walk left on 0, right on 1
        if bit == "0":
            node = node.left
        else:
            node = node.right

        # if we hit a leaf, we found a character. add it and reset to root
        if node.char is not None:
            result.append(node.char)
            node = root

    # return as bytes so file writing works
    if result and isinstance(result[0], int):
        return bytes(result)
    else:
        return "".join(result).encode()


def compress(msg):
    # build the tree and code table same as code()
    tree = build_tree(msg)
    table = build_codes(tree)

    # get the full bitstring for the whole message
    bitstring = "".join(table[c] for c in msg)

    # bits have to fit into whole bytes, so pad the end with 0s to reach a multiple of 8
    padding = (8 - len(bitstring) % 8) % 8
    bitstring += "0" * padding

    compressed = array.array('B')

    # store padding count in the first byte so decompress knows how many to throw away later
    compressed.append(padding)

    # pack every 8 characters of the bitstring into a single real byte
    for i in range(0, len(bitstring), 8):
        byte = 0
        for bit in bitstring[i:i + 8]:
            byte = (byte << 1) | int(bit)  # shift left and tack on the next bit
        compressed.append(byte)

    return compressed, tree


def decompress(msg, decoderRing):
    byteArray = array.array('B', msg)

    # first byte is how many padding bits we added at the end during compress
    padding = byteArray[0]

    # unpack each byte back into 8 bit characters
    bitstring = ""
    for byte in byteArray[1:]:
        bitstring += format(byte, '08b')  # e.g. 13 -> '00001101'

    # chop off the padding bits at the end
    if padding > 0:
        bitstring = bitstring[:-padding]

    # same tree walking logic as decode()
    root = decoderRing
    node = root
    result = []

    for bit in bitstring:
        if bit == "0":
            node = node.left
        else:
            node = node.right

        if node.char is not None:
            result.append(node.char)
            node = root

    if result and isinstance(result[0], int):
        return bytes(result)
    else:
        return "".join(result).encode()


def usage():
    sys.stderr.write("Usage: {} [-c|-d|-v|-w] infile outfile\n".format(sys.argv[0]))
    exit(1)

if __name__=='__main__':
    if len(sys.argv) != 4:
        usage()
    opt = sys.argv[1]
    compressing = False
    decompressing = False
    encoding = False
    decoding = False
    if opt == "-c":
        compressing = True
    elif opt == "-d":
        decompressing = True
    elif opt == "-v":
        encoding = True
    elif opt == "-w":
        decoding = True
    else:
        usage()

    infile = sys.argv[2]
    outfile = sys.argv[3]
    assert os.path.exists(infile)

    if compressing or encoding:
        fp = open(infile, 'rb')
        msg = fp.read()
        fp.close()
        if compressing:
            compr, tree = compress(msg)
            fcompressed = open(outfile, 'wb')
            marshal.dump((pickle.dumps(tree), compr), fcompressed)
            fcompressed.close()
        else:
            enc, tree = code(msg)
            print(msg)
            fcompressed = open(outfile, 'wb')
            marshal.dump((pickle.dumps(tree), enc), fcompressed)
            fcompressed.close()
    else:
        fp = open(infile, 'rb')
        pickleRick, compr = marshal.load(fp)
        tree = pickle.loads(pickleRick)
        fp.close()
        if decompressing:
            msg = decompress(compr, tree)
        else:
            msg = decode(compr, tree)
            print(msg)
        fp = open(outfile, 'wb')
        fp.write(msg)
        fp.close()