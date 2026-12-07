#!/bin/bash

#echo "Total number of arguments: $#"
echo "X:1"
# Loop through all arguments
for arg in "$@"
do
  bash nox1.sh "${arg}"
  bash nox1.sh "${arg}"
  bash nox1.sh "${arg}"

  # Replace 'echo' with the command you want to run for each argument
done
