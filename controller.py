"""
Handles user interaction between the remote control GUI and the TV model.
"""
import os
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QMainWindow
from TelevisionRemoteGUI import Ui_MainWindow
from television import Television


class RemoteController(QMainWindow, Ui_MainWindow):
    """
    Controller class managing TV remote signals, sliders, and screen updates.
    """

    def __init__(self) -> None:
        """
        Initialize remote controls, set slider bounds, and connect buttons.

        Returns:
            None
        """
        super().__init__()
        self.setupUi(self)

        self.tv: Television = Television()

        # screen off and 5 channels
        self.screen_off_path: str = "images/black.png"
        self.channel_images: dict[int, str] = {
            0: "images/oxygen.png",
            1: "images/amc.png",
            2: "images/cnn.png",
            3: "images/espn.png",
            4: "images/discovery.png",
        }

        # slider range
        self.slider_volume.setMinimum(Television.MIN_VOLUME)
        self.slider_volume.setMaximum(Television.MAX_VOLUME)

        # Connect button signals
        self.pushButton_power.clicked.connect(self.power_action)
        self.pushButton_mute.clicked.connect(self.mute_action)
        self.pushButton_channelup.clicked.connect(self.channel_up_action)
        self.pushButton_channeldown.clicked.connect(self.channel_down_action)
        self.pushButton_volumeup.clicked.connect(self.volume_up_action)
        self.pushButton_volumedown.clicked.connect(self.volume_down_action)

        # Connect slider cursor movement
        self.slider_volume.sliderMoved.connect(self.slider_action)

        # (TV starts off)
        self.update_view()

    def power_action(self) -> None:
        """
        Handle power button click event.

        Returns:
            None
        """
        self.tv.power()
        self.update_view()

    def mute_action(self) -> None:
        """
        Handle mute button click event.

        Returns:
            None
        """
        self.tv.mute()
        self.update_view()

    def channel_up_action(self) -> None:
        """
        Handle channel up button click event.

        Returns:
            None
        """
        self.tv.channel_up()
        self.update_view()

    def channel_down_action(self) -> None:
        """
        Handle channel down button click event.

        Returns:
            None
        """
        self.tv.channel_down()
        self.update_view()

    def volume_up_action(self) -> None:
        """
        Handle volume up button click event.

        Returns:
            None
        """
        self.tv.volume_up()
        self.update_view()

    def volume_down_action(self) -> None:
        """
        Handle volume down button click event.

        Returns:
            None
        """
        self.tv.volume_down()
        self.update_view()

    def slider_action(self, value: int) -> None:
        """
        Handle volume slider movement by dragging the cursor.

        Parameters:
            value (int): New slider position (0 to 3).

        Returns:
            None
        """
        self.tv.set_volume(value)
        self.update_view()

    def _set_screen_image(self, file_path: str) -> None:
        """
        Safely load and display an image onto label_screen.

        Parameters:
            file_path (str): Relative path to the image file.

        Returns:
            None
        """
        try:
            if os.path.exists(file_path):
                self.label_screen.setPixmap(QPixmap(file_path))
            else:
                self.label_screen.clear()
        except Exception as error:
            print(f"Error loading image '{file_path}': {error}")
            self.label_screen.clear()

    def update_view(self) -> None:
        """
        Synchronize UI labels and slider with current TV state.

        Returns:
            None
        """
        if not self.tv.get_status():
            # TV is OFF: show black screen, disable and reset slider
            self._set_screen_image(self.screen_off_path)
            self.slider_volume.setValue(Television.MIN_VOLUME)
            self.slider_volume.setEnabled(False)
        else:
            # TV is ON: show active channel image (starts at Channel 0: Oxygen)
            current_channel: int = self.tv.get_channel()
            image_path: str = self.channel_images.get(current_channel, self.screen_off_path)
            self._set_screen_image(image_path)

            # Control slider based on mute
            if self.tv.is_muted():
                # TV is muted
                self.slider_volume.setEnabled(False)
                self.pushButton_volumeup.setEnabled(False)
                self.pushButton_volumedown.setEnabled(False)

            else:
                # TV is not muted
                self.slider_volume.setEnabled(True)
                self.pushButton_volumeup.setEnabled(True)
                self.pushButton_volumedown.setEnabled(True)

                self.slider_volume.blockSignals(True)
                self.slider_volume.setValue(self.tv.get_volume())
                self.slider_volume.blockSignals(False)

