from setuptools import setup, find_packages

setup(
    name='geometry_pkg',
    version='1.0.0',
    description='Пакет для работы с геометрическими фигурами (2D и 3D)',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    author='msnosikova',
    author_email='your.email@example.com',
    url='https://github.com/msnosikova/geometry_pkg',
    packages=find_packages(),
    python_requires='>=3.7',
    scripts=['bin/geometry_demo'],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)