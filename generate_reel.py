#!/usr/bin/env python3
"""
Video Reel Generator
Extracts a random 7-second segment from bRoll.mov, adds captions, and exports as vertical 9:16 MP4.
"""

import os
import random
import re
import shutil
import subprocess
import tempfile
from datetime import datetime

import imageio_ffmpeg
from moviepy import VideoFileClip, TextClip, CompositeVideoClip, concatenate_videoclips


def create_output_folder():
    """Create output folder with timestamp."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    folder_name = f"output_{timestamp}"
    os.makedirs(folder_name, exist_ok=True)
    return folder_name


def get_video_duration(input_file):
    """Get video duration using ffmpeg to avoid moviepy metadata parsing issues."""
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    # Use ffmpeg to get duration (ffprobe might not be available)
    cmd = [
        ffmpeg_exe, '-i', input_file
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    # Parse duration from ffmpeg output
    # Look for "Duration: HH:MM:SS.mmm"
    match = re.search(r'Duration: (\d{2}):(\d{2}):(\d{2})\.(\d{2})', result.stdout)
    if match:
        hours, minutes, seconds, centiseconds = map(int, match.groups())
        total_seconds = hours * 3600 + minutes * 60 + seconds + centiseconds / 100.0
        return total_seconds
    raise RuntimeError(f"Failed to parse video duration from ffmpeg output: {result.stdout}")


def extract_segment_with_ffmpeg(input_file, start_time, duration, output_file):
    """Extract video segment using ffmpeg to avoid moviepy metadata issues."""
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg_exe, '-i', input_file,
        '-ss', str(start_time),
        '-t', str(duration),
        '-c:v', 'libx264', '-c:a', 'aac',
        '-y',  # Overwrite output file
        output_file
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Failed to extract segment: {result.stderr}")
    return output_file


def process_video():
    """Main video processing function."""
    input_file = "bRoll.mov"
    
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Video file not found: {input_file}")
    
    # Get video duration using ffprobe
    print(f"Getting video duration from {input_file}...")
    duration = get_video_duration(input_file)
    
    print(f"Video duration: {duration:.2f} seconds")
    
    # Calculate random start time
    if duration < 7:
        # If video is shorter than 7 seconds, loop it
        print("Video is shorter than 7 seconds, will loop to fill 7 seconds")
        start_time = 0
    else:
        start_time = random.uniform(0, duration - 7)
    
    print(f"Extracting segment starting at {start_time:.2f} seconds...")
    
    # Extract 7-second clip using ffmpeg to avoid metadata parsing issues
    temp_dir = tempfile.mkdtemp()
    temp_segment = os.path.join(temp_dir, "segment.mp4")
    
    try:
        if duration < 7:
            # Loop the video to make it 7 seconds using ffmpeg
            # First extract the whole video, then loop it
            temp_full = os.path.join(temp_dir, "full.mp4")
            extract_segment_with_ffmpeg(input_file, 0, duration, temp_full)
            
            # Calculate how many loops needed
            loops_needed = int(7 / duration) + 1
            loop_list = [temp_full] * loops_needed
            
            # Use ffmpeg concat to loop
            concat_file = os.path.join(temp_dir, "concat.txt")
            with open(concat_file, 'w') as f:
                for loop_file in loop_list:
                    f.write(f"file '{loop_file}'\n")
            
            ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
            cmd = [
                ffmpeg_exe, '-f', 'concat', '-safe', '0', '-i', concat_file,
                '-t', '7',  # Limit to exactly 7 seconds
                '-c:v', 'libx264', '-c:a', 'aac',
                '-y', temp_segment
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"Failed to loop video: {result.stderr}")
        else:
            extract_segment_with_ffmpeg(input_file, start_time, 7, temp_segment)
        
        # Now load the extracted segment with moviepy
        print("Loading extracted segment...")
        clip = VideoFileClip(temp_segment)
        
        # Resize to 9:16 aspect ratio (1080x1920)
        print("Resizing to 9:16 aspect ratio (1080x1920)...")
        target_width = 1080
        target_height = 1920
        
        # Calculate crop to maintain aspect ratio and center
        clip_aspect = clip.w / clip.h
        target_aspect = target_width / target_height
        
        if clip_aspect > target_aspect:
            # Video is wider, crop width
            new_width = clip.h * target_aspect
            x_center = clip.w / 2
            clip = clip.cropped(x_center=x_center, width=new_width)
        else:
            # Video is taller, crop height
            new_height = clip.w / target_aspect
            y_center = clip.h / 2
            clip = clip.cropped(y_center=y_center, height=new_height)
        
        # Resize to exact dimensions
        clip = clip.resized((target_width, target_height))
        
        font_name = "Arial"
        print(f"Using font: {font_name}")
        
        # Create main caption (visible for full 7 seconds)
        print("Adding main caption...")
        main_caption = TextClip(
            font=font_name,
            text="5 things I wish I knew before learning to code",
            font_size=60,
            color='white',
            size=(target_width - 100, None),  # Leave some margin
            method='caption',  # Auto-wrap text
            margin=(20, 30)  # Add padding: (horizontal, vertical) - extra bottom for descenders
        ).with_duration(7)
        
        # Position main caption slightly above center to make room for subcaption
        # Account for descenders by using top positioning instead of center
        main_height = main_caption.h
        main_y = target_height // 2 - 100  # Offset up to make room
        # Position from top of text (accounting for descenders in the margin)
        main_caption = main_caption.with_position(('center', main_y))
        
        # Create subcaption (appears at 4 seconds)
        print("Adding subcaption...")
        subcaption = TextClip(
            font=font_name,
            text="(Read caption)",
            font_size=40,
            color='white',
            size=(target_width - 100, None),
            method='caption',
            margin=(20, 30)  # Add padding: extra bottom for descenders
        ).with_start(4).with_duration(3)
        
        # Position subcaption below main caption, ensuring it fits in frame
        # Account for descenders in positioning
        spacing = 30
        subcaption_height = subcaption.h
        # Position it below main caption: main_y + half main height + spacing
        # Add extra space for descenders
        descender_padding = 20  # Extra space for descenders
        subcaption_y = main_y + main_height // 2 + spacing + subcaption_height // 2 + descender_padding
        
        # Ensure subcaption doesn't go below frame (leave 80px margin from bottom for descenders)
        max_y = target_height - subcaption_height // 2 - 80
        subcaption_y = min(subcaption_y, max_y)
        
        subcaption = subcaption.with_position(('center', subcaption_y))
        
        # Composite all clips
        print("Compositing video with captions...")
        final_video = CompositeVideoClip([clip, main_caption, subcaption])
        
        # Create output folder
        output_folder = create_output_folder()
        output_path = os.path.join(output_folder, "reel.mp4")
        
        # Export video
        print(f"Exporting to {output_path}...")
        final_video.write_videofile(
            output_path,
            codec='libx264',
            audio_codec='aac',
            fps=24,
            preset='medium',
            bitrate='8000k'
        )
        
        # Clean up
        clip.close()
        final_video.close()
        
        print(f"\n✓ Video exported successfully to: {output_path}")
        return output_path
    finally:
        # Clean up temp files
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    try:
        process_video()
    except Exception as e:
        print(f"Error: {e}")
        raise

