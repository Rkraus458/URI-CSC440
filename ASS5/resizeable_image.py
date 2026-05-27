import imagematrix

# Naive algorithm:
# The recurrence is T(h) = 3 * T(h-1) which solves to O(w * 3^h), or O(n * 3^n) for square images.
# For every row you go down the number of calls triples so it gets out of hand fast.
# You can see this in the benchmarks where going from 11x11 to 12x12 jumps from 0.37s to 1.16s, almost exactly 3x.

# DP algorithm:
# The recurrence is T(n) = w * h which solves to O(w * h), or O(n^2) for square images.
# Every pixel gets computed exactly once and thats it.
# The benchmarks back this up. Going from 100x100 to 1000x1000 is 10x bigger but takes about 100x longer,
# which is what you would expect from something quadratic.

# Do the results make sense?
# Yeah, The naive solution blows up almost immediately and you can only test it on tiny images.
# The DP solution handles images up to 1000x1000 in under 6 seconds no problem.
# You cant really compare them on the same input sizes because anything the naive can handle is too small
# to meaningfully time with DP, and anything worth timing with DP would take forever with naive.


class ResizeableImage(imagematrix.ImageMatrix):
    def best_seam(self, dp=True):
        self.energy_cache = {}
        if not dp:
            return self.naive_best_seam()
        return self.dp_best_seam()

    # cache energy so we don't recompute it for the same pixel
    def get_energy(self, i, j):
        if (i, j) not in self.energy_cache:
            self.energy_cache[(i, j)] = self.energy(i, j)
        return self.energy_cache[(i, j)]

    # recursively find the best seam starting at (i, j) going down
    def naive_seam(self, i, j):
        if j == self.height - 1:
            return (self.get_energy(i, j), [(i, j)])
        best = None
        for ni in [i-1, i, i+1]:
            if 0 <= ni < self.width:
                result = self.naive_seam(ni, j+1)
                if best is None or result[0] < best[0]:
                    best = result
        return (self.get_energy(i, j) + best[0], [(i, j)] + best[1])

    # try every starting pixel in the top row, return the best seam
    def naive_best_seam(self):
        best = None
        for i in range(self.width):
            result = self.naive_seam(i, 0)
            if best is None or result[0] < best[0]:
                best = result
        return best[1]

    def dp_best_seam(self):
        # fill top row with just energy values
        dp = {}
        for i in range(self.width):
            dp[i, 0] = self.get_energy(i, 0)

        # fill the rest of the table row by row
        for j in range(1, self.height):
            for i in range(self.width):
                best_above = min(dp[ni, j-1] for ni in [i-1, i, i+1] if 0 <= ni < self.width)
                dp[i, j] = self.get_energy(i, j) + best_above

        # find the min in the last row
        best_i = min(range(self.width), key=lambda i: dp[i, self.height-1])

        # trace back up to reconstruct the seam
        seam = [(best_i, self.height-1)]
        for j in range(self.height-2, -1, -1):
            i = seam[-1][0]
            best_i = min([ni for ni in [i-1, i, i+1] if 0 <= ni < self.width], key=lambda ni: dp[ni, j])
            seam.append((best_i, j))

        # reverse so it goes top to bottom
        seam.reverse()
        return seam

    def remove_best_seam(self):
        self.remove_seam(self.best_seam())