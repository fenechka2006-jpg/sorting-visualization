import numpy as np
import matplotlib.pyplot as plt
import os

def read_all_steps(filename):
    with open(filename, 'r') as file:
        steps = []
        for line in file:
            step_data = list(map(int, line.strip().split()))
            steps.append(step_data)
    return steps

def visualize_and_save_frames(steps, output_dir, sort_name):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    array_length = len(steps[0])
    max_value = max(steps[0])
    
    for i, step in enumerate(steps):
        plt.figure(figsize=(10, 6))
        plt.bar(list(range(len(step))), step, color='lightgreen')
        plt.title(f"{sort_name} Sort - Step {i+1}/{len(steps)}", fontsize=16)
        plt.xlabel("Index", fontsize=14)
        plt.ylabel("Value", fontsize=14)
        plt.xlim(0, array_length)
        plt.ylim(0, max_value + 10)
        plt.grid(True, alpha=0.3)
        
        # Сохраняем кадр
        frame_path = os.path.join(output_dir, f"frame_{i:04d}.png")
        plt.savefig(frame_path, dpi=100, bbox_inches='tight')
        plt.close()
        
        if i % 50 == 0:
            print(f"Saved frame {i+1}/{len(steps)}")

if __name__ == "__main__":
    # Читаем данные
    steps = read_all_steps("../data/insertion_steps.txt")
    
    # Визуализируем и сохраняем кадры
    visualize_and_save_frames(steps, "../data/insertion_frames", "Insertion")
    
    # Создаем видео из кадров
    import subprocess
    subprocess.run([
        "ffmpeg", "-framerate", "60", "-i", "../data/insertion_frames/frame_%04d.png",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "../videos/insertion_sort.mp4"
    ])
    
    print("Video created: ../videos/insertion_sort.mp4")
