
import argparse
import sys
import os
from pathlib import Path

def stringquote(s):
    return '\"%s\"' % s

def parseVarLine(line):
	firstSplit = line.split(':',1)
	varName = firstSplit[0]
	typeAndVal = firstSplit[1].split('=',1)
	varType = typeAndVal[0]
	varVal = typeAndVal[1]

	return (varName, varType, varVal)

def stealOptions(fn, varsToSteal):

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
				if varType=='STRING':
					varVal = stringquote(varVal)
				if varName in varsToSteal:
					opts[varName] = (varType, varVal)

	return opts

varsToSteal = [
		'BUILD_SHARED_LIBS',
		'CMAKE_BUILD_TYPE',
		'CMAKE_SKIP_BUILD_RPATH',
		'CMAKE_BUILD_WITH_INSTALL_RPATH',
		'CMAKE_INSTALL_RPATH_USE_LINK_PATH',
		'CMAKE_CXX_COMPILER',
		'CMAKE_C_COMPILER',
		'CMAKE_Fortran_COMPILER',
		'CMAKE_CXX_FLAGS',
		'CMAKE_C_FLAGS',
		'CMAKE_Fortran_FLAGS'
    ]

macosVarsToSteal = [
		'CMAKE_MACOSX_RPATH',
		'CMAKE_OSX_DEPLOYMENT_TARGET'
    ]


def configureCMake(localSetup):

    parser = argparse.ArgumentParser(description="CMake driver for HelloSundance");

    parser.add_argument('--prefix', action='store', default='${PWD}')
    parser.add_argument('--src', action='store',
        default=localSetup.src_dir)
    parser.add_argument('--trilinos-root', action='store',
        default=localSetup.trilinos_root_dir)
    parser.add_argument('--trilinos-build', action='store',
        default='CLANG-OPT')
    parser.add_argument('--dryrun', action='store_true', default=False)

    args = parser.parse_args()
    cmakeOpts = {}

    isMac = os.uname().sysname == 'Darwin'

    trilinos_build = args.trilinos_root + '/BUILDS/' + args.trilinos_build
    print('TRILINOS_ROOT_DIR is [{}]'.format(trilinos_build))

    trilinosCache = trilinos_build + '/CMakeCache.txt'
    stolenOpts = stealOptions(trilinosCache, varsToSteal)
    if isMac:
        macOpts = stealOptions(trilinosCache, macosVarsToSteal)
        stolenOpts = stolenOpts | macOpts

    cmakeOpts.update({
        "TRILINOS_ROOT_DIR" : ("FILEPATH", trilinos_build)
        })

    cmakeOpts.update(stolenOpts)

    cmakeOpts.update( {
        "CMAKE_INSTALL_RPATH" : ("FILEPATH", '\"%s;%s;%s\"'
            % (args.prefix+"/python",args.prefix+"/lib", trilinos_build+"/lib")),
        "CMAKE_INSTALL_NAME_DIR" : ("FILEPATH", args.prefix+"/lib"),
        "CMAKE_INSTALL_PREFIX" : ("FILEPATH", args.prefix),
        "Python3_ROOT_DIR" : ("FILEPATH", localSetup.Python3_ROOT_DIR)
    })

    cmd = 'cmake -Wno-dev'

    for key in cmakeOpts.keys():
        val = cmakeOpts[key];
        cmd = cmd + " -D%s:%s=%s\\\n" % (key,  val[0], val[1])

    cmd = cmd + ' -S ' + args.src + ' -B .'


    if args.dryrun==True:
        print('Options: ')
        for key in cmakeOpts.keys():
            val = cmakeOpts[key]
            print('%64s %s:%s' % (key, val[0], val[1]))
        print("command is: ", cmd)
        sys.exit()
    else:
        print(args.src)
        os.system(cmd)
