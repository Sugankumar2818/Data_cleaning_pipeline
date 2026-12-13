from setuptools import setup, find_packages

setup(
    name='data-cleaning-helper',
    version='0.1.1',
    author='Sugankumar S',
    author_email='sugankumar2818@gmail.com',
    description='A helper library for building and managing data pipelines',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/Sugankumar2818/data-cleaning-helper',
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
    install_requires=[
        'pandas'
    ],
)