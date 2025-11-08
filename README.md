# Video Text Editor

Script untuk mengedit teks di video - mengganti "lanay" dengan "tijee"

## File yang Tersedia

### 1. `edit_video_text.py`
Script sederhana untuk menambahkan teks "tijee" di tengah video.

**Cara menggunakan:**
```bash
python3 edit_video_text.py
```

**Output:** `/vercel/sandbox/uploads/output_tijee.mp4`

### 2. `edit_video_advanced.py`
Script advanced dengan opsi kustomisasi (posisi, ukuran, warna).

**Cara menggunakan:**
```bash
# Teks di tengah (default)
python3 edit_video_advanced.py 0

# Teks di bawah
python3 edit_video_advanced.py 1

# Teks di atas
python3 edit_video_advanced.py 2
```

## Hasil

Video asli: `uploads/9e9b4ef6-ca6a-423a-99ff-43714abfe03d (1).mp4`
- Durasi: 1.03 detik
- Resolusi: 1280x720
- FPS: 29.97

Video hasil edit: `uploads/output_tijee.mp4`
- Teks "tijee" ditambahkan di tengah video
- Warna putih dengan outline hitam
- Font: Noto Sans

## Kustomisasi

Untuk mengubah teks, posisi, atau style, edit file `edit_video_advanced.py` pada bagian `configs`:

```python
configs = [
    {
        'output': '/vercel/sandbox/uploads/tijee_custom.mp4',
        'text': 'TEKS ANDA',           # Ubah teks
        'position': ('center', 'center'), # Posisi: 'top', 'bottom', 'center'
        'font_size': 80,                # Ukuran font
        'text_color': 'white'           # Warna: 'white', 'yellow', 'red', dll
    }
]
```

## Dependencies

- Python 3.9+
- moviepy 2.1.2+
- pillow
- imageio
- imageio-ffmpeg

Semua dependencies sudah terinstall di environment ini.