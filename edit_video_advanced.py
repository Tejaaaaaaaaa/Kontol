#!/usr/bin/env python3
"""
Advanced script to edit text overlay in video with customizable options
"""

from moviepy import VideoFileClip, TextClip, CompositeVideoClip
import os
import sys

def edit_video_text(input_path, output_path, new_text="tijee", 
                   position=('center', 'center'), font_size=70, 
                   text_color='white', bg_color=None):
    """
    Load video and add text overlay
    
    Args:
        input_path: Path to input video
        output_path: Path to output video
        new_text: Text to display
        position: Position of text (e.g., 'center', 'top', 'bottom', ('left', 'top'))
        font_size: Size of the font
        text_color: Color of the text
        bg_color: Background color (None for transparent)
    """
    print(f"Loading video from: {input_path}")
    
    # Load the video
    video = VideoFileClip(input_path)
    
    print(f"Video duration: {video.duration} seconds")
    print(f"Video size: {video.size}")
    print(f"Video fps: {video.fps}")
    
    # Create text clip
    txt_clip = TextClip(
        text=new_text,
        font_size=font_size,
        color=text_color,
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf',
        duration=video.duration,
        bg_color=bg_color,
        stroke_color='black',
        stroke_width=2
    ).with_position(position)
    
    # Composite the text over the video
    final_video = CompositeVideoClip([video, txt_clip])
    
    print(f"Writing output video to: {output_path}")
    
    # Write the result
    final_video.write_videofile(
        output_path,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        fps=video.fps
    )
    
    print("Video processing complete!")
    
    # Close clips
    video.close()
    final_video.close()

if __name__ == "__main__":
    input_video = "/vercel/sandbox/uploads/9e9b4ef6-ca6a-423a-99ff-43714abfe03d (1).mp4"
    
    # You can customize these parameters:
    configs = [
        {
            'output': '/vercel/sandbox/uploads/tijee_center.mp4',
            'text': 'tijee',
            'position': ('center', 'center'),
            'font_size': 80,
            'text_color': 'white'
        },
        {
            'output': '/vercel/sandbox/uploads/tijee_bottom.mp4',
            'text': 'tijee',
            'position': ('center', 'bottom'),
            'font_size': 70,
            'text_color': 'yellow'
        },
        {
            'output': '/vercel/sandbox/uploads/tijee_top.mp4',
            'text': 'tijee',
            'position': ('center', 'top'),
            'font_size': 70,
            'text_color': 'white'
        }
    ]
    
    if not os.path.exists(input_video):
        print(f"Error: Input video not found at {input_video}")
        exit(1)
    
    # Process with first config by default
    config = configs[0]
    
    # Allow command line argument to select config
    if len(sys.argv) > 1:
        idx = int(sys.argv[1])
        if 0 <= idx < len(configs):
            config = configs[idx]
    
    edit_video_text(
        input_video, 
        config['output'],
        new_text=config['text'],
        position=config['position'],
        font_size=config['font_size'],
        text_color=config['text_color']
    )
    
    print(f"\n✓ Output saved to: {config['output']}")
    print(f"\nTo create other versions, run:")
    for i, cfg in enumerate(configs):
        print(f"  python3 edit_video_advanced.py {i}  # {cfg['output'].split('/')[-1]}")
