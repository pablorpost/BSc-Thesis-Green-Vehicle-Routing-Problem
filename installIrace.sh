sudo apt-get install r-base
Rscript -e "install.packages('irace', repos='https://cloud.r-project.org')"
export PATH="$(Rscript -e "cat(paste0(system.file(package='irace', 'bin', mustWork=TRUE), ':'))" 2> /dev/null)${PATH}"
mkdir tuning
cp installIrace_insideTuning.sh tuning/installIrace_insideTuning.sh
chmod +x tuning/installIrace_insideTuning.sh
cd ./tuning/ && ./installIrace_insideTuning.sh