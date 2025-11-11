

# Add an executable and test. 

ADD_EXEC_AND_TEST(TransientHeat2D ${${PROJECT_NAME}_LIBS})

ADD_EXEC_AND_TEST(LotkaVolterra2D ${${PROJECT_NAME}_LIBS})


# #############################################################
# You probably won't need to modify anything after this!
#
# DON'T CHANGE ANYTHING BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# #############################################################

# Tell CMake to look for headers in the source directory
INCLUDE_DIRECTORIES(${CMAKE_SOURCE_DIR}/src)

