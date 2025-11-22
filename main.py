from contextlib import contextmanager
from dataclasses import dataclass
from typing import TypedDict, cast

import click
from pyaudio import PyAudio


@click.command()
def list_cmd():
    with open_pyaudio() as pyaudio:
        for device in iter_devices(pyaudio):
            print(
                f"{device.index:2d}: {device.device_name} "
                f"[{device.api_name} in={device.input_channels} out={device.output_channels}]"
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


class PyAudioDeviceDict(TypedDict):
    index: int
    name: str
    maxInputChannels: int
    maxOutputChannels: int
    hostApi: int


class PyAudioHostApiDict(TypedDict):
    index: int
    name: str


@dataclass
class Device:
    index: int
    api_name: str
    device_name: str
    input_channels: int
    output_channels: int


def iter_devices(pyaudio: PyAudio):
    host_apis = [
        cast(
            PyAudioHostApiDict,
            pyaudio.get_host_api_info_by_index(host_api_idx),
        )
        for host_api_idx in range(pyaudio.get_host_api_count())
    ]

    for device_idx in range(pyaudio.get_device_count()):
        device_info = cast(
            PyAudioDeviceDict,
            pyaudio.get_device_info_by_index(device_idx),
        )
        host_api = host_apis[device_info["hostApi"]]

        yield Device(
            index=device_info["index"],
            api_name=host_api["name"],
            device_name=device_info["name"],
            input_channels=device_info["maxInputChannels"],
            output_channels=device_info["maxOutputChannels"],
        )


if __name__ == "__main__":
    main()
