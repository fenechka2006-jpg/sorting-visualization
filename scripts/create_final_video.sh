#!/bin/bash

echo "Creating final comparison video..."

# Создаем видео с тремя сортировками рядом
ffmpeg \
  -i ../videos/bubble_sort.mp4 \
  -i ../videos/insertion_sort.mp4 \
  -i ../videos/quick_sort.mp4 \
  -filter_complex \
  "[0:v][1:v][2:v]hstack=inputs=3[row]; \
   [row]scale=1920:1080" \
  -c:v libx264 \
  -preset slow \
  -crf 18 \
  ../videos/all_sorts_comparison.mp4

echo "Final video created: ../videos/all_sorts_comparison.mp4"
