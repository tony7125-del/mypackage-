from setuptools import  setup, find_packages  # type: ignore
 
setup(
    name= 'My_package',
    version= '0.1',
    packages=  find_packages(exclude=["test*"]),
    license= 'MIT',
    description=  "EDSA exaple of python package",
    long_description= open('Readme.Md').read(),
    install_requires=['numpy'],
    url= 'https://github.com/<username>/<package-name>',
    author= '<Your Name>',
    author_email= '<Your Email>'

)