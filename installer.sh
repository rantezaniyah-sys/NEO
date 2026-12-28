#!/bin/bash

PYTHON_VERSION="3.13.17"
INSTALLER="python-$PYTHON_VERSION-amd64.exe"
echo "Installing Python $PYTHON_VERSION..."
curl -L "https://www.python.org/ftp/python/$PYTHON_VERSION/$INSTALLER" -o "$INSTALLER"

if [ $? -ne 0 ]; then
  echo "Failed to download Python."
  exit 1
fi
./"$INSTALLER" /quiet InstallAllUsers=0 PrependPath=1
if [ $? -eq 0 ]; then
  echo "Python installed successfully!"
else
  echo "Python installation failed."
  exit 1
fi

python -m pip install pygame==2.6.1 PyOpenGL==3.1.9

rm "$INSTALLER"
