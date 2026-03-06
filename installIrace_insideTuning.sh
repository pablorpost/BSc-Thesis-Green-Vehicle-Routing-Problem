/usr/local/lib/R/site-library/irace/bin/irace --init

rm ./configurations.txt
cp ../tuningDone/configurations.txt ./configurations.txt
rm ./forbidden.txt
cp ../tuningDone/forbidden.txt ./forbidden.txt
rm ./instances-list.txt
cp ../tuningDone/instances-list.txt ./instances-list.txt
rm ./parameters.txt
cp ../tuningDone/parameters.txt ./parameters.txt
rm ./scenario.txt
cp ../tuningDone/scenario.txt ./scenario.txt

mkdir Instances
cp ../Instances/CMT/vrp/* ./Instances/
rm ./Instances/vrpinfo.txt
rm ./Instances/vrpnc1.txt
rm ./Instances/vrpnc3.txt
rm ./Instances/vrpnc5.txt
rm ./Instances/vrpnc7.txt
rm ./Instances/vrpnc9.txt
rm ./Instances/vrpnc11.txt
rm ./Instances/vrpnc13.txt

chmod +x *