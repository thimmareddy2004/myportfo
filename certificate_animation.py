import bpy

# Clear existing mesh objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False, confirm=False)

# Set text
text = "Certificate Of Achievement"

# Create text object
bpy.ops.object.text_add(location=(0, 0, 0))
obj = bpy.context.object
obj.data.body = text
obj.data.size = 1.5

# Set animation frame range
bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 100

# Animate text with keyframes
for frame in range(1, 101):  # Frame 1 to 100
    bpy.context.scene.frame_set(frame)
    obj.rotation_euler[2] = (frame - 1) / 10  # Rotate around Z-axis
    obj.keyframe_insert(data_path="rotation_euler", index=2)

# Reset to frame 1
bpy.context.scene.frame_set(1)

print("Animation created! Press spacebar to play the animation.")