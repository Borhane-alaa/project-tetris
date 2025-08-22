from setuptools import setup, find_packages

setup(
    name='tetris-python',
    version='0.1',
    author='Your Name',
    author_email='your.email@example.com',
    description='A Tetris-like game implemented in Python that can run in a web browser.',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'flask',  # or 'fastapi' if you choose to use FastAPI
        'pygame',  # if using pygame for the standalone version
        # add other dependencies as needed
    ],
    entry_points={
        'console_scripts': [
            'tetris=main:main',  # assuming main.py has a main function to start the game
        ],
    },
)