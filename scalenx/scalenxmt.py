#!/usr/bin/env python3

"""
=======
ScaleNx
=======

-----------------------------------
Scale2x and Scale3x image rescaling
-----------------------------------

:Abstract: Current module comprise **Scale2x** and **Scale3x** `[1]`_
    image rescaling functions, implemented in pure Python, with
    multithreading support to be used with no-GIL Python.

Usage
-----

Scale2x::

    scaled_image = scalenxmt.scale2x(source_image)

Scale3x::

    scaled_image = scalenxmt.scale3x(source_image)

where:

- ``source_image``: input image as list of lists (rows) of lists (pixels)
        of int (channel values);
- ``scaled_image``: output image as list of lists (rows) of lists (pixels)
        of int (channel values).

References
----------

`[1]`_. Original description of Scale2x and Scale3x algorithms by `Andrea Mazzoleni`_.

.. _[1]: https://www.scale2x.it/algorithm

.. _Andrea Mazzoleni: https://www.scale2x.it/authors

----
The Developer site: `The Toad's Slimy Mudhole`_

.. _The Toad's Slimy Mudhole: https://dnyarri.github.io

`ScaleNx`_ explanations and illustrations page for current
ScaleNx Python implementation.

.. _ScaleNx: https://dnyarri.github.io/scalenx.html

ScaleNx source repositories: `ScaleNx@Github`_, `ScaleNx@Gitflic`_.

.. _ScaleNx@Github: https://github.com/Dnyarri/PixelArtScaling

.. _ScaleNx@Gitflic: https://gitflic.ru/project/dnyarri/pixelartscaling

`Changelog`_ for current implementation:

.. _Changelog: https://github.com/Dnyarri/PixelArtScaling/blob/main/CHANGELOG.md

"""

__author__ = 'Ilya Razmanov'
__copyright__ = '(c) 2024-2027 Ilya Razmanov'
__credits__ = ['Andrea Mazzoleni', 'Ilya Razmanov']
__license__ = 'unlicense'
__version__ = '2026.1.1.314'
__maintainer__ = 'Ilya Razmanov'
__email__ = 'ilyarazmanov@gmail.com'
__status__ = 'Production'

from concurrent.futures import ThreadPoolExecutor


def scale2x(image3d: list[list[list[int]]]) -> list[list[list[int]]]:
    """Scale2x image rescale.
    ----

    :param image3d: 3D nested list (image) of lists (rows) of lists (pixels)
        of int (channel values); coordinate system match Photoshop, *i.e.*
        origin is top left corner, channels order is LA or RGBA from 0 to top;
    :type image3d: list[list[list[int]]]
    :return: 3D nested list of the same structure as input,
        rescaled in X and Y directions twice using Scale2x.
    :rtype: list[list[list[int]]]

    """

    # ↓ determining source image size from list
    Y, X, Z = (len(image3d), len(image3d[0]), len(image3d[0][0]))

    # ↓ creating new image list
    scaled_image: list[list[list[int]]] = [[(0,) * Z] * (2 * X) for y in range(2 * Y)]

    def _dva(A: list[int], B: list[int], C: list[int], D: list[int], E: list[int]):
        """Scale2x conditional tree function."""

        r1 = r2 = r3 = r4 = E

        if A != D and C != B:
            if A == C:
                r1 = C
            if A == B:
                r2 = B
            if D == C:
                r3 = C
            if D == B:
                r4 = B
        return r1, r2, r3, r4

    def _row(y):
        """Reading source row, overwriting two result rows."""

        # ↓ First pixel in a row, "repeat edge" mode.
        A = image3d[max(y - 1, 0)][0]
        B = image3d[y][min(1, X - 1)]
        C = E = image3d[y][0]
        D = image3d[min(y + 1, Y - 1)][0]

        scaled_image[2 * y][0], scaled_image[2 * y][1], scaled_image[1 + 2 * y][0], scaled_image[1 + 2 * y][1] = _dva(A, B, C, D, E)

        # ↓ Next pixels in a row, reusing previous kernel.
        for x in range(1, X):
            C = E
            E = B
            A = image3d[max(y - 1, 0)][x]
            B = image3d[y][min(x + 1, X - 1)]
            D = image3d[min(y + 1, Y - 1)][x]

            scaled_image[2 * y][2 * x], scaled_image[2 * y][1 + 2 * x], scaled_image[1 + 2 * y][2 * x], scaled_image[1 + 2 * y][1 + 2 * x] = _dva(A, B, C, D, E)

    # ↓ Finally processing the image
    with ThreadPoolExecutor() as row_executor:
        row_executor.map(_row, range(Y))

    return scaled_image


def scale3x(image3d: list[list[list[int]]]) -> list[list[list[int]]]:
    """Scale3x image rescale.
    ----

    :param image3d: 3D nested list (image) of lists (rows) of lists (pixels)
        of int (channel values); coordinate system match Photoshop, *i.e.*
        origin is top left corner, channels order is LA or RGBA from 0 to top;
    :type image3d: list[list[list[int]]]
    :return: 3D nested list of the same structure as input,
        rescaled in X and Y directions thrice using Scale3x.
    :rtype: list[list[list[int]]]

    """

    # ↓ determining source image size from list
    Y, X, Z = (len(image3d), len(image3d[0]), len(image3d[0][0]))

    # ↓ creating new image list
    scaled_image: list[list[list[int]]] = [[(0,) * Z] * (3 * X) for y in range(3 * Y)]

    def _tri(A: list[int], B: list[int], C: list[int], D: list[int], E: list[int], F: list[int], G: list[int], H: list[int], I: list[int]):
        """Scale3x conditional tree function."""

        r1 = r2 = r3 = r4 = r5 = r6 = r7 = r8 = r9 = E

        if B != H and D != F:
            if D == B:
                r1 = D
            if (D == B and E != C) or (B == F and E != A):
                r2 = B
            if B == F:
                r3 = F
            if (D == B and E != G) or (D == H and E != A):
                r4 = D
            # central pixel r5 = E set already
            if (B == F and E != I) or (H == F and E != C):
                r6 = F
            if D == H:
                r7 = D
            if (D == H and E != I) or (H == F and E != G):
                r8 = H
            if H == F:
                r9 = F
        return r1, r2, r3, r4, r5, r6, r7, r8, r9

    def _row(y):
        """Reading source row, overwriting three result rows."""

        # ↓ First pixel in a row, "repeat edge" mode.
        A = B = image3d[max(y - 1, 0)][0]
        C = image3d[max(y - 1, 0)][min(1, X - 1)]
        D = E = image3d[y][0]
        F = image3d[y][min(1, X - 1)]
        G = H = image3d[min(y + 1, Y - 1)][0]
        I = image3d[min(y + 1, Y - 1)][min(1, X - 1)]

        (
            scaled_image[3 * y][0],
            scaled_image[3 * y][1],
            scaled_image[3 * y][2],
            scaled_image[1 + 3 * y][0],
            scaled_image[1 + 3 * y][1],
            scaled_image[1 + 3 * y][2],
            scaled_image[2 + 3 * y][0],
            scaled_image[2 + 3 * y][1],
            scaled_image[2 + 3 * y][2],
        ) = _tri(A, B, C, D, E, F, G, H, I)

        # ↓ Next pixels in a row, reusing previous kernel.
        for x in range(1, X):
            A = B
            B = C
            C = image3d[max(y - 1, 0)][min(x + 1, X - 1)]

            D = E
            E = F
            F = image3d[y][min(x + 1, X - 1)]

            G = H
            H = I
            I = image3d[min(y + 1, Y - 1)][min(x + 1, X - 1)]

            (
                scaled_image[3 * y][3 * x],
                scaled_image[3 * y][1 + 3 * x],
                scaled_image[3 * y][2 + 3 * x],
                scaled_image[1 + 3 * y][3 * x],
                scaled_image[1 + 3 * y][1 + 3 * x],
                scaled_image[1 + 3 * y][2 + 3 * x],
                scaled_image[2 + 3 * y][3 * x],
                scaled_image[2 + 3 * y][1 + 3 * x],
                scaled_image[2 + 3 * y][2 + 3 * x],
            ) = _tri(A, B, C, D, E, F, G, H, I)

    # ↓ Finally processing the image
    with ThreadPoolExecutor() as row_executor:
        row_executor.map(_row, range(Y))

    return scaled_image


# ↓ Dummy stub for standalone execution attempt
if __name__ == '__main__':
    print('Module to be imported, not run as standalone.')
    need_help = input('Would you like to read some help (y/n)?')
    if need_help.startswith(('y', 'Y')):
        import scalenxmt

        help(scalenxmt)
