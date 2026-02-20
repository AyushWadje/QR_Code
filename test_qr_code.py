import sys
from unittest.mock import MagicMock

# Mock qrcode before importing qr_code to handle missing dependency in environment
mock_qrcode = MagicMock()
sys.modules["qrcode"] = mock_qrcode

import qr_code

def test_generate_qr_code_default_params():
    """Test QR code generation with default parameters."""
    # Setup
    mock_qrcode.QRCode.reset_mock()
    mock_qr_instance = MagicMock()
    mock_qrcode.QRCode.return_value = mock_qr_instance
    mock_img = MagicMock()
    mock_qr_instance.make_image.return_value = mock_img

    data = "https://example.com"

    # Execute
    img = qr_code.generate_qr_code(data)

    # Assert
    mock_qrcode.QRCode.assert_called_once_with(version=1, box_size=5, border=5)
    mock_qr_instance.add_data.assert_called_once_with(data)
    mock_qr_instance.make.assert_called_once_with(fit=True)
    mock_qr_instance.make_image.assert_called_once_with(fill_color='black', back_color='white')
    assert img == mock_img

def test_generate_qr_code_custom_params():
    """Test QR code generation with custom parameters."""
    # Setup
    mock_qrcode.QRCode.reset_mock()
    mock_qr_instance = MagicMock()
    mock_qrcode.QRCode.return_value = mock_qr_instance
    mock_img = MagicMock()
    mock_qr_instance.make_image.return_value = mock_img

    data = "some custom data"
    version = 10
    box_size = 10
    border = 2
    fill_color = 'red'
    back_color = 'yellow'

    # Execute
    img = qr_code.generate_qr_code(
        data,
        version=version,
        box_size=box_size,
        border=border,
        fill_color=fill_color,
        back_color=back_color
    )

    # Assert
    mock_qrcode.QRCode.assert_called_once_with(version=version, box_size=box_size, border=border)
    mock_qr_instance.add_data.assert_called_once_with(data)
    mock_qr_instance.make.assert_called_once_with(fit=True)
    mock_qr_instance.make_image.assert_called_once_with(fill_color=fill_color, back_color=back_color)
    assert img == mock_img
