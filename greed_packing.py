class Box:
    def __init__(self, width, length, height):
        self.width = width
        self.length = length
        self.height = height
        self.pos = (0, 0, 0)

    def __repr__(self):
        return (f"Box(L={self.length}, W={self.width}, H={self.height}) "
                f"at (x={self.pos[0]}, y={self.pos[1]}, z={self.pos[2]})")


class Container:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height
        self.free_spaces = [(0, 0, 0, length, width, height)]
        self.placed_boxes = []

    def __repr__(self):
        boxes_info = "\n".join(f"  {b}" for b in self.placed_boxes)
        return (
            f"Container(L={self.length}, W={self.width}, H={self.height})\n"
            f"Placed boxes ({len(self.placed_boxes)}):\n"
            f"{boxes_info if boxes_info else '  None'}"
        )

    def fits(self, l, w, h, space):
        sx, sy, sz, sl, sw, sh = space
        return l <= sl and w <= sw and h <= sh

    def overlaps(self, box, pos):
        bx, by, bz = pos
        bl, bw, bh = box.length, box.width, box.height
        for b in self.placed_boxes:
            x1, y1, z1 = b.pos
            l1, w1, h1 = b.length, b.width, b.height
            if (bx < x1 + l1 and bx + bl > x1 and
                by < y1 + w1 and by + bw > y1 and
                bz < z1 + h1 and bz + bh > z1):
                return True
        return False

    def split_space(self, space, box, pos):
        sx, sy, sz, sl, sw, sh = space
        bx, by, bz = pos
        bl, bw, bh = box.length, box.width, box.height
        new_spaces = []

        if sl - bl > 0:
            new_spaces.append((bx + bl, by, bz, sl - bl, bw, bh))
        if sw - bw > 0:
            new_spaces.append((bx, by + bw, bz, bl, sw - bw, bh))
        if sh - bh > 0:
            new_spaces.append((bx, by, bz + bh, bl, bw, sh - bh))

        if sl - bl > 0 and sw - bw > 0:
            new_spaces.append((bx + bl, by + bw, bz, sl - bl, sw - bw, bh))
        if sl - bl > 0 and sh - bh > 0:
            new_spaces.append((bx + bl, by, bz + bh, sl - bl, bw, sh - bh))
        if sw - bw > 0 and sh - bh > 0:
            new_spaces.append((bx, by + bw, bz + bh, bl, sw - bw, sh - bh))
        if sl - bl > 0 and sw - bw > 0 and sh - bh > 0:
            new_spaces.append((bx + bl, by + bw, bz + bh, sl - bl, sw - bw, sh - bh))

        return new_spaces

    def fill_container(self, boxes):
        self.free_spaces = [(0, 0, 0, self.length, self.width, self.height)]
        self.placed_boxes.clear()

        for box in boxes:
            placed = False
            for space in list(self.free_spaces):
                orientations = [
                    (box.length, box.width, box.height),
                    (box.length, box.height, box.width),
                    (box.width, box.length, box.height),
                    (box.width, box.height, box.length),
                    (box.height, box.length, box.width),
                    (box.height, box.width, box.length)
                ]
                for l, w, h in orientations:
                    if self.fits(l, w, h, space):
                        pos = (space[0], space[1], space[2])
                        if not self.overlaps(Box(w, l, h), pos):
                            placed_box = Box(w, l, h)
                            placed_box.pos = pos
                            self.placed_boxes.append(placed_box)

                            self.free_spaces.remove(space)
                            self.free_spaces.extend(self.split_space(space, placed_box, pos))
                            placed = True
                            break
                if placed:
                    break