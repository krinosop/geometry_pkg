"""
Конфигурация сборки пакета geometry_pkg.

Используется setuptools для установки пакета через pip.
"""
from setuptools import setup, find_packages

setup(
    name='geometry_pkg',
    version='0.0.1',
    description='Пакет для работы с геометрическими фигурами (2D и 3D)',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    author='Кузнецова Евгения',
    url='https://github.com/krinosop/geometry_pkg',
    packages=find_packages(),
    python_requires='>=3.7',
    scripts=['bin/geometry_pkg'],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)