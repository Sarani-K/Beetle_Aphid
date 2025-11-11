

# We'll install any solver parameter files into the "tests" directory

# List the files to install
SET(PARAM_FILES
	amesos.xml
	anasazi-ml.xml
	aztec-ifpack.xml
	aztec-ml.xml
	aztec-native.xml
	aztec.xml
	belos-ifpack.xml
	belos-ml.xml
	bicgstab.xml
	gmres.xml
	ifpackParams.xml
	mlParams.xml
	nox-amesos.xml
	nox-aztec-ml.xml
	nox-aztec.xml
	nox-belos-ifpack.xml
	nox-newton.xml
	nox.xml
	pcd-outer-belos.xml
	playa-newton-amesos.xml
	playa-newton-armijo.xml
	poissonParams.xml
	userPrecParams.xml
)

# Do the installation
INSTALL(FILES ${PARAM_FILES} DESTINATION tests)
