

def parseVarLine(line):
	firstSplit = line.split(':')
	varName = firstSplit[0]
	typeAndVal = firstSplit[1].split('=')
	varType = typeAndVal[0]
	varVal = typeAndVal[1]

	return (varName, varType, varVal)

def stealOptions(fname, varsToSteal):

	opts = {}

	with open(fn, 'r') as f:
		line = f.readline()
		while line:
			str = line.strip()
			line = f.readline()
			if len(str)==0:
				continue
			elif str[0]=='#' or str[0]=='/':
				continue
			else:
				varName, varType, varVal = parseVarLine(str)
				if varName in varsToSteal:
					opts[varName] = (varType, varVal)

	return opts

if __name__=='__main__':
	vars = (
		'BUILD_SHARED_LIBS',
		'CMAKE_BUILD_TYPE',
		'CMAKE_SKIP_BUILD_RPATH',
		'CMAKE_BUILD_WITH_INSTALL_RPATH',
		'CMAKE_INSTALL_RPATH_USE_LINK_PATH',
		'CMAKE_MACOSX_RPATH',
		'CMAKE_OSX_DEPLOYMENT_TARGET',
		'CMAKE_CXX_COMPILER',
		'CMAKE_C_COMPILER',
		'CMAKE_Fortran_COMPILER',
		'CMAKE_CXX_FLAGS',
		'CMAKE_C_FLAGS',
		'CMAKE_Fortran_FLAGS'
	)

	fn = '/Users/katharine/Code/TTUTrilinos/BUILDS/MPI-CLANG-OPT/CMakeCache.txt'

	print(stealOptions(fn, vars))
