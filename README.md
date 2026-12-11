# Sunrise Hotel Room Booking System

**Module:** COM3003 – Programming Practice  
**Assessment:** Assessment 2  
**Language:** Python  
**GUI:** Tkinter

## 1. Project overview

Sunrise Hotel Room Booking System is a desktop application designed to help hotel reception staff manage room availability and customer bookings.

## 2. Main features

- Display rooms with room number, room type, price per night and availability.
- Make a booking by entering the customer name, contact number, check-in date and number of nights.
- Calculate the booking bill using the room price and number of nights.
- Cancel an existing booking and make the room available again.
- Display current bookings.
- Display GBP exchange rates for EUR and USD using the Frankfurter API.

## 3. Project files

| File | Purpose |
|---|---|
| `main.py` | Main application, classes and Tkinter graphical interface. |
| `test_hotel.py` | Unit tests for the hotel booking functions and exchange-rate API handling. |
| `requirements.txt` | Python packages required by the project. |
| `build_exe.bat` | Windows batch file to build the standalone EXE. |
| `README.md` | Project information and instructions. |
| `test_results.txt` | Record of the unit-test run. |

## 4. Requirements

- Python 3 installed on the computer.
- Windows is recommended for creating and running the submitted Windows EXE.
- An internet connection is required for the live exchange-rate feature.

## 5. Run the application from Python

1. Extract the project ZIP file.
2. Open the project folder in Command Prompt.
3. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python main.py
   ```

## 6. Create the Windows executable (.exe)

The project includes `build_exe.bat`.

1. Extract the project folder on a Windows computer with Python installed.
2. Open the project folder.
3. Double-click `build_exe.bat`.
4. Wait for PyInstaller to finish.
5. The executable will be created in:

   `dist\SunriseHotel.exe`

Run `SunriseHotel.exe` to open the application.

**Important:** PyInstaller builds an executable for the operating system on which it is run. To create the Windows `.exe` for submission, run `build_exe.bat` on Windows. The ZIP package includes the build script, but does not contain a Windows executable.

## 7. Run the unit tests

Open Command Prompt in the project folder and run:

```bash
python -m unittest -v
```

The tests check initial room availability, successful booking, rejection of double bookings, invalid dates and nights, cancellation, missing bookings, and API response/error handling.

## 8. Booking information and limitations

- The application starts with eight sample rooms.
- Booking records are stored in memory while the application is running.
- Booking records are not saved after the application is closed.
- The exchange-rate screen requires an internet connection and depends on the external Frankfurter API.
- The room list and room prices are sample data and can be changed in `main.py`.

## 9. Notes

Submit the Python source file(s), the Windows executable built on Windows, and the GitHub repository link/evidence of meaningful commits as required by the assessment brief.
