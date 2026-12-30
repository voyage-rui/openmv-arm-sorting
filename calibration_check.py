"""用模拟数据检查平面坐标转换误差。仅用 Python 标准库，不连接任何硬件。"""

from math import hypot, sqrt


def table_point(pixel):
    """假设相机正对桌面，图像中心为原点，每像素对应 0.5 毫米。"""
    u, v = pixel
    return (u - 160) * 0.5, (120 - v) * 0.5


def check_points(samples):
    """输入一组（像素中心，桌面参考坐标），返回各点误差和均方根误差。"""
    errors = []
    for pixel, (x_ref, y_ref) in samples:
        x, y = table_point(pixel)
        errors.append(hypot(x - x_ref, y - y_ref))
    if not errors:
        raise ValueError("请提供至少一个检查点")
    rms = sqrt(sum(e * e for e in errors) / len(errors))
    return errors, rms


if __name__ == "__main__":
    # 三组虚构的检查点，与视频中的样机参数无关。
    points = [((160, 120), (0, 0)), ((200, 100), (19, 10)), ((80, 160), (-37, -16))]
    errors, rms = check_points(points)
    print("模拟数据 · 平面标定检查")
    for (pixel, ref), error in zip(points, errors):
        print(f"像素 {pixel} → 估计 {table_point(pixel)} mm，参考 {ref} mm，偏差 {error:.2f} mm")
    print(f"均方根误差 {rms:.2f} mm，最大偏差 {max(errors):.2f} mm")
