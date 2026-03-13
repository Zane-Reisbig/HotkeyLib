from threading import Event

from . import Lib, Exceptions


def waitForPress(key: str | list[str], timeout: int | None = None) -> str:
    keys: list[str]

    if type(key) == str:
        keys = [key]
    elif type(key) == list:
        keys = key
    else:
        raise TypeError(f'cannot wait for "key" of type - {repr(type(key))}')

    pressedEvent = Event()
    pressedKey: str = ""

    def keyPressed(sender: Lib.KeyHook, args: Lib.KeyPressedEventPackage):
        nonlocal pressedKey

        if args.isPress:
            return

        pressedKey = args.key
        pressedEvent.set()

    hooks: list[Lib.KeyHook] = []

    try:
        for key in keys:
            hooks.append(Lib.KeyHook(key, keyPressed))

        wasWaitSuccessful = pressedEvent.wait(timeout=timeout)

        if not wasWaitSuccessful:
            raise Exceptions.TimeoutException(
                f"TIMEOUT::Waiting for keys - {repr(keys)}"
            )
        return pressedKey

    finally:
        [hook.releaseHook() for hook in hooks]
