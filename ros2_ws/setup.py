from setuptools import setup
setup(name='nurse_call', version='1.0.0', packages=['nurse_call'],
      package_data={'nurse_call': ['index.html']}, zip_safe=False,
      data_files=[('share/ament_index/resource_index/packages', ['resource/nurse_call']),
                  ('share/nurse_call', ['package.xml'])],
      entry_points={'console_scripts': [
          'input_node = nurse_call.sensor:main',
          'monitor = nurse_call.monitor:main']})
