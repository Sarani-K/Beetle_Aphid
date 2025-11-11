#include "HelloSundance.hpp"
#include "PlayaOut.hpp"
#include <iostream>

namespace Sundance {

void helloSundance() {
	
	using namespace Playa;

	Out::root() << "Hello, Sundance!" << std::endl;
}

}