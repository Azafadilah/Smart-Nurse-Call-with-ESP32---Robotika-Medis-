"""Peluncur dua node ROS 2 dari source. Tidak memerlukan instalasi global."""
import argparse
import json
import multiprocessing as mp
import os
from pathlib import Path
import socket
import sys
import threading
import time
from urllib.request import build_opener, ProxyHandler, Request
import webbrowser

ROOT = Path(__file__).resolve().parent
URL = 'http://127.0.0.1:8765/'
HTTP = build_opener(ProxyHandler({}))


def node(role, port, stop_event=None):
    # Jalankan entry point yang sama dengan setup.py, di dua proses terpisah.
    sys.path.insert(0, str(ROOT / 'ros2_ws' / 'src' / 'nurse_call'))
    if os.name == 'nt':
        # Python 3.8+ membatasi pencarian DLL untuk ekstensi native.
        dll_path = Path(sys.prefix) / 'Library' / 'bin'
        if dll_path.is_dir():
            dll_handle = os.add_dll_directory(str(dll_path))
    sys.argv = [role]
    if role == 'monitor':
        from nurse_call.monitor import main
    else:
        from nurse_call.sensor import main
        sys.argv += ['--ros-args', '-p', 'port:=' + port if port else 'sim:=true']
    main(stop_event)


def check(processes):
    for proc in processes:
        if proc.exitcode is not None:
            raise RuntimeError(f'Proses {proc.name} berhenti. Periksa pesan di atas.')


def state():
    with HTTP.open(URL + 'state', timeout=2) as response:
        return json.load(response)


def wait_for(processes, ready, seconds, message):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        check(processes)
        try:
            data = state()
            if ready(data):
                return data
        except OSError:
            pass
        time.sleep(0.25)
    raise RuntimeError(message)


def test_ros(processes):
    print('Menunggu tiga panggilan di /nurse_call (sekitar 18 detik)...', flush=True)
    result = wait_for(processes, lambda s: len(s['rows']) >= 3, 35,
                      'Belum menerima tiga panggilan simulasi.')
    observed = [(r['ms'], r['priority'], r['status']) for r in result['rows'][:3]]
    if not result['online'] or observed != [(1000, 0, 0), (3000, 1, 0), (6000, 2, 0)]:
        raise RuntimeError(f'Data simulasi tidak sesuai: {observed}')
    for step in (1, 2):
        request = Request(URL + f'act/3/{step}', method='POST', headers={'X-Nurse': 'desk'})
        with HTTP.open(request, timeout=2) as response:
            if response.status != 200 or state()['rows'][2]['status'] != step:
                raise RuntimeError('Perubahan status darurat gagal.')
    print('LULUS: dua node ROS 2, 3 prioritas, Terima dan Selesai.')


def choose_port():
    from serial.tools.list_ports import comports
    ports = list(comports())
    if not ports:
        raise RuntimeError('Port serial tidak ditemukan. Periksa kabel data dan driver USB.')
    for i, item in enumerate(ports, start=1):
        print(f'[{i}] {item.device} - {item.description}')
    number = input('Ketik nomor urut port ESP32, lalu Enter: ').strip()
    if not number.isdecimal() or not 1 <= int(number) <= len(ports):
        raise RuntimeError('Pilihan port tidak valid.')
    return ports[int(number) - 1].device


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['simulasi', 'uji', 'esp32'], default='simulasi', nargs='?')
    args = parser.parse_args()
    os.environ['ROS_AUTOMATIC_DISCOVERY_RANGE'] = 'LOCALHOST'
    os.environ['ROS_DOMAIN_ID'] = '42'
    os.environ['RMW_IMPLEMENTATION'] = 'rmw_fastrtps_cpp'
    os.environ.pop('ROS_LOCALHOST_ONLY', None)
    os.environ.pop('ROS_STATIC_PEERS', None)
    with socket.socket() as probe:
        try:
            if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                probe.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            else:
                probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            probe.bind(('127.0.0.1', 8765))
        except OSError as exc:
            raise RuntimeError('Port 8765 sedang dipakai. Tutup monitor sebelumnya.') from exc
    port = choose_port() if args.mode == 'esp32' else None
    processes = []
    ctx = mp.get_context('spawn')
    stop = ctx.Event()
    try:
        for role in ('monitor', 'input_node'):
            proc = ctx.Process(name=role, target=node, args=(role, port, stop), daemon=True)
            proc.start()
            processes.append(proc)
            if role == 'monitor':
                wait_for(processes, lambda s: 'rows' in s, 30, 'Monitor gagal dimulai.')
        if not port:
            wait_for(processes, lambda s: s['online'] and s['source'] == 'Simulasi ROS',
                     30, 'Monitor tidak menerima pesan ROS 2 dari input_node.')
        if args.mode == 'uji':
            test_ros(processes)
            return
        print('Dashboard:', URL, flush=True)
        if port:
            print(f'Tunggu indikator ESP32 terhubung di {port}. Tutup Serial Monitor Arduino.')
        else:
            print('Simulasi aktif. Satu panggilan baru setiap 6 detik.')
        webbrowser.open(URL)
        print('Tekan ENTER di jendela ini untuk menghentikan kedua node.', flush=True)

        def read_enter():
            sys.stdin.readline()
            stop.set()

        threading.Thread(target=read_enter, daemon=True).start()
        while not stop.wait(0.5):
            check(processes)
    finally:
        stop.set()
        for proc in reversed(processes):
            proc.join(4)
            if proc.is_alive():
                proc.kill()
                proc.join()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('Dihentikan.')
    except (OSError, RuntimeError, ImportError, EOFError) as error:
        sys.exit(f'GAGAL: {error}')
