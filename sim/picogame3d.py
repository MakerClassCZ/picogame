"""Sim parity for the ``picogame3d`` module (CircuitPython 11): the perspective and 3D functions
that moved out of ``picogame`` - ``mode7``, ``road``, ``road_edges``, ``raycast``, ``project`` and the
``FLOAT`` flag. Same signatures as the C bindings; the implementations live in picogame.py."""
import picogame as _pg

FLOAT = _pg._FLOAT


def mode7(canvas, texture, horizon, y_off, z, rx0, ry0, rsx, rsy, cam_x, cam_y):
    return canvas._mode7(texture, horizon, y_off, z, rx0, ry0, rsx, rsy, cam_x, cam_y)


def road(canvas, ri0, tab, rl, rr, d05_q8, d07_q8, colors):
    return canvas._road(ri0, tab, rl, rr, d05_q8, d07_q8, colors)


def road_edges(rl, rr, hw, n, cx0, dist, cfg):
    return _pg._road_edges(rl, rr, hw, n, cx0, dist, cfg)


def raycast(map, mw, mh, posx, posy, lrx, lry, srx, sry, sh, stride, ncols, wcolors, top, bot, col, dist,
            runs=None):
    return _pg._raycast(map, mw, mh, posx, posy, lrx, lry, srx, sry, sh, stride, ncols, wcolors, top, bot,
                        col, dist, runs)


def project(cam, pts, n, out_sx, out_sy):
    return _pg._project(cam, pts, n, out_sx, out_sy)
