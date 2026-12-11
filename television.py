"""
Contains the Television class that handles power, channels, and volume logic.
"""
class Television:
    """
    A class representing the logic of a television remote control.
    """

    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 3
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 4  # 5 channels: 0 (Oxygen) to 4 (Discovery)

    def __init__(self) -> None:
        """
        Set default values for status, mute, volume, and channel.
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Turn the TV on or off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Mute or unmute the TV when powered on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase the channel, wrapping around to minimum if at maximum.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Decrease the channel, wrapping around to maximum if at minimum.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase the volume up to maximum and unmute.
        """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Decrease the volume down to minimum and unmute.
        """
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def set_volume(self, value: int) -> None:
        """
        Set volume directly from slider cursor and unmute.
        """
        if self.__status and Television.MIN_VOLUME <= value <= Television.MAX_VOLUME:
            self.__muted = False
            self.__volume = value

    def get_status(self) -> bool:
        """
        Return the current power status of the television.
        """
        return self.__status

    def get_channel(self) -> int:
        """
        Return the current channel index.
        """
        return self.__channel

    def get_volume(self) -> int:
        """
        Return the current volume level.
        """
        return self.__volume

    def is_muted(self) -> bool:
        """
        Return whether the television is currently muted.
        """
        return self.__muted

    def __str__(self) -> str:
        """
        Return the formatted string showing the TV's status.
        """
        if self.__muted:
            display_volume: int = Television.MIN_VOLUME
        else:
            display_volume = self.__volume
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {display_volume}"
