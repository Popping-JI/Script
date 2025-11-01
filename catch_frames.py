import cv2
import os

def extract_frames(video_path, frames_per_sec_to_extract, output_folder="output"):
    """
    从视频中提取指定数量的帧并按要求命名保存。

    :param video_path: 视频文件的路径
    :param frames_per_sec_to_extract: 每秒要提取的帧数
    :param output_folder: 输出帧的文件夹名称
    """
    
    # 1. 检查视频文件是否存在
    if not os.path.exists(video_path):
        print(f"错误：找不到视频文件 '{video_path}'")
        return

    # 2. 创建输出文件夹
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"已创建文件夹: {output_folder}")

    # 3. 打开视频文件
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"错误：无法打开视频文件 '{video_path}'")
        return

    # 4. 获取视频的原始FPS（每秒帧数）
    video_fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"视频原始FPS: {video_fps:.2f}")
    
    # --- 核心逻辑 ---
    
    frame_count = 0           # 视频中的总帧计数器
    target_second = 1         # 目标秒数（用于命名，例如 1.x, 2.x）
    target_frame_in_second = 1 # 目标秒内的帧数（用于命名，例如 x.1, x.2）

    while cap.isOpened():
        # 读取一帧
        ret, frame = cap.read()

        # 如果 ret 为 False，表示视频已结束
        if not ret:
            break

        # 计算当前帧的时间戳（秒）
        # frame_count 是从0开始的，所以 0 / video_fps = 0.0 秒
        current_timestamp = frame_count / video_fps
        frame_count += 1

        # 我们要查找的目标时间戳
        # 例如：
        # 第1秒第1帧 (1.1) -> 目标时间戳 (1-1) + (1-1)/10 = 0.0s
        # 第1秒第10帧 (1.10) -> 目标时间戳 (1-1) + (10-1)/10 = 0.9s
        # 第2秒第1帧 (2.1) -> 目标时间戳 (2-1) + (1-1)/10 = 1.0s
        target_timestamp = (target_second - 1) + (target_frame_in_second - 1) / frames_per_sec_to_extract

        # 检查当前帧的时间戳是否已经达到或超过了我们的目标时间戳
        # 我们保存 *第一帧* 满足此条件的图像
        if current_timestamp >= target_timestamp:
            
            # 构建文件名：[秒].[帧].jpg
            filename = f"{target_second}.{target_frame_in_second}.jpg"
            filepath = os.path.join(output_folder, filename)

            # 保存帧
            cv2.imwrite(filepath, frame)
            print(f"已保存: {filepath} (时间戳: {current_timestamp:.3f}s)")

            # 更新目标，查找下一帧
            target_frame_in_second += 1
            
            # 如果这一秒的帧数已经提完，重置帧数并进入下一秒
            if target_frame_in_second > frames_per_sec_to_extract:
                target_frame_in_second = 1
                target_second += 1

    # 释放资源
    cap.release()
    print("--- 处理完成 ---")

# --- 主程序入口 ---
if __name__ == "__main__":
    # 1. 设置视频路径为 video.mp4
    video_file_path = "video.mp4"

    # 2. 您要求的参数：每秒拆分10帧
    frames_to_extract = 10
    
    # 3. 您要求的输出文件夹
    output_directory = "output"

    # 4. 执行函数
    extract_frames(video_file_path, frames_to_extract, output_directory)