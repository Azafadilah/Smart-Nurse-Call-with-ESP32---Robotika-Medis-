from setuptools import setup

package_name = 'nurse_call'

setup(
    name=package_name,
    version='1.0.0',

    packages=[package_name],

    # Konfigurasi dashboard HTML
    package_data={
        package_name: ['index.html'],
    },

    # Registrasi package ROS 2
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],

    install_requires=['setuptools'],
    zip_safe=False,

    # Informasi pengembang
    maintainer='Tim Smart Nurse Call System',
    maintainer_email='team@example.org',

    author=(
        'Sultan Rayyanir Yursyadul Rizq, '
        'Jordi Dwi Setiawan, '
        'Azaria Fadilah'
    ),

    description=(
        'Smart Nurse Call System berbasis ESP32 dan ROS 2 '
        'dengan klasifikasi prioritas panggilan berdasarkan '
        'durasi penekanan tombol BOOT dan dashboard monitoring.'
    ),

    license='Unspecified',

    # Registrasi executable ROS 2
    entry_points={
        'console_scripts': [
            'input_node = nurse_call.sensor:main',
            'monitor = nurse_call.monitor:main',
        ],
    },
)
