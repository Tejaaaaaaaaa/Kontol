#!/usr/bin/env python3
"""
Script to edit text overlay in video - replacing 'lanay' with 'tijee'
"""

from moviepy import VideoFileClip, TextClip, CompositeVideoClip
import os

def edit_video_text(input_path, output_path):
    """
    Load video and add text overlay to replace existing text
    """
    print(f"Loading video from: {input_path}")
    
    # Load the video
    video = VideoFileClip(input_path)
    
    print(f"Video duration: {video.duration} seconds")
    print(f"Video size: {video.size}")
    print(f"Video fps: {video.fps}")
    
    # Create text clip with "tijee"
    # Adjust these parameters based on where the original text appears
    txt_clip = TextClip(
        text="tijee",
        font_size=70,
        color='white',
        font='/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf',
        duration=video.duration
    ).with_position(('center', 'center'))
    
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
    output_video = "/vercel/sandbox/uploads/output_tijee.mp4"
    
    if not os.path.exists(input_video):
        print(f"Error: Input video not found at {input_video}")
        exit(1)
    
    edit_video_text(input_video, output_video)
    print(f"\nOutput saved to: {output_video}")
