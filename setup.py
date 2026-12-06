"""Paket Docassemble Kesenen Legi (docassemble.kesenenlegi).

Berisi tiga wawancara berbahasa Indonesia: intake bantuan hukum,
surat kuasa khusus, dan kalkulator waris faraid. Pasang pada server
Docassemble lewat Package Management dari repo GitHub ini.
"""
import os
import sys
from setuptools import setup, find_packages

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'docassemble'))

setup(
    name='docassemble.kesenenlegi',
    version='0.1.0',
    description='Wawancara hukum berbahasa Indonesia: intake bantuan hukum, surat kuasa khusus, kalkulator faraid',
    long_description='Paket Docassemble Kesenen Legi, lab legal tech terbuka Indonesia. Hasil wawancara adalah alat bantu, bukan nasihat hukum.',
    author='Ahmad Sayyid Al Adam',
    author_email='',
    license='MIT',
    url='https://github.com/Sayyidaladam/kesenenlegi',
    packages=find_packages(),
    namespace_packages=['docassemble'],
    install_requires=[],
    zip_safe=False,
    package_data={'docassemble.kesenenlegi': ['data/questions/*', 'data/templates/*', 'data/static/*']},
)
