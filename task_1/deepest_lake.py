import random
import matplotlib.pyplot as plt

class Lake:
    def __init__(self, l_ws, l_ws_i, bottom, r_ws=None, r_ws_i=None):
        self.l_ws = l_ws
        self.l_ws_i = l_ws_i

        self.r_ws = r_ws
        self.r_ws_i = r_ws_i

        self.bottom = bottom

        self.deep = min(self.l_ws, self.r_ws) - bottom

    def draw(self, peaks):
        x = list(range(26))

        plt.plot(x[self.l_ws_i:self.r_ws_i + 1], peaks[self.l_ws_i:self.r_ws_i + 1], color='red')
        plt.axhline(y=min(self.l_ws, self.r_ws), linestyle="--", color="green", label="Lake Upper Bound")
        plt.axhline(y=self.bottom, linestyle="--", color="green", label="Lake Lower Bound")

    @classmethod
    def find_lakes(cls, peaks):
        deepest_lake = None

        i = 0
        while i < len(peaks) - 1:
            if peaks[i + 1] >= peaks[i]:
                i += 1
                continue

            l_ws = i

            max_r_peak = -1
            max_r_peak_i = -1
            j = l_ws + 1
            best_r_peak_i = -1

            while j < len(peaks):
                if peaks[j] >= peaks[l_ws]:
                    best_r_peak_i = j
                    break
                if peaks[j] > max_r_peak:
                    max_r_peak = peaks[j]
                    max_r_peak_i = j
                j += 1

            if best_r_peak_i == -1:
                if max_r_peak_i == -1:
                    break
                r_ws = max_r_peak_i
            else:
                r_ws = best_r_peak_i

            if r_ws <= l_ws + 1:
                i = r_ws
                continue

            lake = cls(peaks[l_ws], l_ws, min(peaks[l_ws + 1:r_ws]), peaks[r_ws], r_ws)

            i = r_ws

            if deepest_lake is not None:
                deepest_lake = deepest_lake if deepest_lake.deep > lake.deep else lake
                continue

            deepest_lake = lake

        return deepest_lake


def main():
    peaks = [random.randint(0, 26) for _ in range(26)]

    print('List of peaks:')
    print(peaks)

    lake = Lake.find_lakes(peaks)

    print('Depth of the deepest lake: ', lake.deep)

    plt.plot(range(26), peaks)

    lake.draw(peaks)

    plt.show()

if __name__ == '__main__':
    main()
