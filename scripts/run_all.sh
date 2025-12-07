#!/bin/bash

echo "====================================="
echo "Sorting Algorithms Visualization"
echo "====================================="

# Компилируем все алгоритмы
echo "1. Compiling algorithms..."
cd ../algorithms

echo "   - Bubble Sort..."
gcc -o bubble_sort bubble_sort.c

echo "   - Insertion Sort..."
gcc -o insertion_sort insertion_sort.c

echo "   - Quick Sort..."
gcc -o quick_sort quick_sort.c

# Запускаем алгоритмы
echo ""
echo "2. Running algorithms and generating data..."

echo "   - Running Bubble Sort..."
./bubble_sort

echo "   - Running Insertion Sort..."
./insertion_sort

echo "   - Running Quick Sort..."
./quick_sort

# Визуализируем
echo ""
echo "3. Creating visualizations..."
cd ../visualizer

echo "   - Creating Bubble Sort video..."
python3 bubble_visualizer.py

echo "   - Creating Insertion Sort video..."
python3 insertion_visualizer.py

echo "   - Creating Quick Sort video..."
python3 quick_visualizer.py

echo ""
echo "====================================="
echo "All videos created in ../videos/"
echo "====================================="
ls -la ../videos/
