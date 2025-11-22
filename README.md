# PortAudio setup in a container

## Docker

You need to specify the host `audio` group id, so it can be added to the container user.

Copy the `.env.template` to `.env` and fill in the `AUDIO_GID`.

## Podman on Fedora

For rootless containers SELinux must allow containers to use devices, such as `/dev/snd` for ALSA:

```sh
setsebool -P container_use_devices=true
```

- https://github.com/containers/podman/discussions/20875
- https://www.redhat.com/en/blog/files-devices-podman
- https://www.redhat.com/en/blog/supplemental-groups-podman-containers
- https://docs.podman.io/en/latest/markdown/podman-run.1.html
