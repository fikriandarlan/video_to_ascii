from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="video-to-ascii",
    version="0.1.0",
    author="Nama Anda",
    author_email="email@contoh.com",
    description="Convert video to moving ASCII art in terminal",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username-anda/video_to_ascii",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        "opencv-python",
        "Pillow",
        "numpy",
    ],
    entry_points={
        "console_scripts": [
            "vid2ascii = scripts.play:main",  # jika play.py punya fungsi main()
        ],
    },
)

def main():
    # panggil kode yang sudah ada di if __name__...
    pass

if __name__ == "__main__":
    main()