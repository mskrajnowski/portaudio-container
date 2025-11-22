from contextlib import contextmanager
from typing import TypedDict, cast

import click
from pyaudio import PyAudio


@click.command()
def list_cmd():
    with open_pyaudio() as pyaudio:
        for device in iter_devices(pyaudio):
            print(
                f"{device['index']:2d}: {device['name']} "
                f"[in={device['maxInputChannels']} "
                f"out={device['maxOutputChannels']}]"
            )


@click.group()
def main():
    pass


main.add_command(list_cmd)


@contextmanager
def open_pyaudio():
    pyaudio = PyAudio()

    try:
        yield pyaudio
    finally:
        pyaudio.terminate()


class DeviceDict(TypedDict):
    index: int
    name: str
    maxInputChannels: int
    maxOutputChannels: int


def iter_devices(pyaudio: PyAudio):
    for device_idx in range(pyaudio.get_device_count()):
        device_info = cast(
            DeviceDict,
            pyaudio.get_device_info_by_index(device_idx),
        )
        yield device_info


if __name__ == "__main__":
    main()
