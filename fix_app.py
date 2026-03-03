import os

# Read the file
with open('app.py', 'r') as f:
    lines = f.readlines()

# Fix lines
new_lines = []
for i, line in enumerate(lines):
    if i == 39:  # line 40 (0-indexed is 39)
        new_lines.append("    file_path = os.path.join('upload', upload_file.name)\n")
    elif i == 40:  # line 41 (0-indexed is 40)
        new_lines.append("    with open(file_path, 'wb') as f:\n")
    elif i == 44:  # line 45 (0-indexed is 44)
        new_lines.append("    input_img_features = extract_features_from_images(file_path, model)\n")
    else:
        new_lines.append(line)

# Write back
with open('app.py', 'w') as f:
    f.writelines(new_lines)

print('File updated successfully')
