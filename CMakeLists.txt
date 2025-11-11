# Set the name of your project. Change to suit your project.
SET(PROJECT_NAME HelloSundance)
# Set the name of the library your project will build. 
# Change to suit your project.
SET(LIB_NAME helloSundance)

# ###########################################################################
# If you're building a C++ library and some executables, 
# you probably don't need to modify anything after this point. 
#
# DON'T CHANGE ANYTHING BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# ###########################################################################

# CMake requires this be in the top file and not in an include file
CMAKE_MINIMUM_REQUIRED(VERSION 3.20 FATAL_ERROR)

# Tell CMake that we're using C, CXX, and (possibly later) fortran.
PROJECT(${PROJECT_NAME} CXX C)

MESSAGE("TRILINOS_ROOT_DIR is ${TRILINOS_ROOT_DIR}")

ENABLE_TESTING() 

# ###########################################################################
# Grab some variable definitions from the Trilinos installation

MESSAGE("second TRILINOS_ROOT_DIR is ${TRILINOS_ROOT_DIR}")
MESSAGE("Getting Trilinos configuration information from [${TRILINOS_ROOT_DIR}]")
INCLUDE("${TRILINOS_ROOT_DIR}/lib/cmake/Sundance/SundanceConfig.cmake")

# Inherit compiler definition and flags from Sundance.
SET(CMAKE_CXX_COMPILER ${Sundance_CXX_COMPILER})
SET(CMAKE_C_COMPILER ${Sundance_C_COMPILER})
SET(CMAKE_Fortran_COMPILER ${Sundance_FORTRAN_COMPILER})

# Get library specifications from Sundance
SET(SUNDANCE_LIBS "")
FOREACH(ITEM ${Sundance_LIBRARIES})
SET(SUNDANCE_LIBS "${SUNDANCE_LIBS} -l${ITEM}")
ENDFOREACH()
FOREACH(ITEM ${Sundance_TPL_LIBRARIES})
SET(SUNDANCE_LIBS "${SUNDANCE_LIBS} ${ITEM}")
ENDFOREACH()

MESSAGE("Sundance libraries are [${SUNDANCE_LIBS}]\n")

SET(BUILD_SHARED_LIBS ${Sundance_BUILD_SHARED_LIBS})

SET(${PROJECT_NAME}_EXT_LIBS ${SUNDANCE_LIBS})
STRING(STRIP ${${PROJECT_NAME}_EXT_LIBS} ${PROJECT_NAME}_EXT_LIBS)

MESSAGE("Extra libs are [${${PROJECT_NAME}_EXT_LIBS}]\n")

SET(CMAKE_EXE_LINKER_FLAGS ${Sundance_EXTRA_LD_FLAGS})
SET(CMAKE_SHARED_LINKER_FLAGS ${Sundance_EXTRA_LD_FLAGS})

INCLUDE_DIRECTORIES( ${Sundance_INCLUDE_DIRS}
    ${CMAKE_SOURCE_DIR}/src
    ${CMAKE_CURRENT_BINARY_DIR}/include)
LINK_DIRECTORIES( ${Sundance_LIBRARY_DIRS} ${CMAKE_SOURCE_DIR}/src)


# ############################################################

INCLUDE(${CMAKE_SOURCE_DIR}/cmake/CMakeHelpers.cmake)


LINK_LIBRARIES(${${PROJECT_NAME}_EXT_LIBS})

SET(${PROJECT_NAME}_LIBS ${LIB_NAME})

MESSAGE("${PROJECT_NAME}_LIBS are [${${PROJECT_NAME}_LIBS}]\n")

# ############################################################

# Cmake through directory tree

CONFIGURE_FILE(src/${PROJECT_NAME}Config.hpp.in include/${PROJECT_NAME}Config.hpp)


ADD_SUBDIRECTORY(etc)
ADD_SUBDIRECTORY(src)
ADD_SUBDIRECTORY(tests)

INSTALL(DIRECTORY src DESTINATION include FILES_MATCHING PATTERN "*.hpp")

INSTALL(DIRECTORY tests DESTINATION .)

ENABLE_TESTING()
