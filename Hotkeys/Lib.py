import keyboard
import typing

T_OnFinishedCallback = typing.Callable[["KeyHook", "KeyPressedEventPackage"], None]


class KeyPressedEventPackage:
    isPress: bool
    key: str

    def __init__(self, key: str, isPress: bool) -> None:
        self.isPress = isPress
        self.key = key


class KeyHook:
    rawKey: str
    onFinished: T_OnFinishedCallback

    _hookCallback: typing.Callable[[], None] | None

    def __init__(
        self,
        rawKey: str,
        onFinished: T_OnFinishedCallback,
    ):
        self.rawKey = rawKey
        self.onFinished = onFinished
        self._hookCallback = keyboard.hook_key(self.rawKey, self._onPress)

    def _onPress(self, event: keyboard.KeyboardEvent):
        self.onFinished(
            self,
            KeyPressedEventPackage(
                event.name, True if event.event_type == "down" else False  # type: ignore
            ),
        )

    def releaseHook(self):
        if self._hookCallback == None:
            return

        keyboard.unhook(self._hookCallback)
        self._hookCallback = None
