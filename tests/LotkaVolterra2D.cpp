#include "Sundance.hpp"

Expr uExact(const Expr& t) {

	const double Pi = 4.0*atan(1.0);
	Expr x = new CoordExpr(0);
	Expr y = new CoordExpr(1);

	Expr r = 0.5*(1.0 + cos(Pi*x))*cos(Pi*y)*exp(sin(t));

	Expr w = exp(sin(t))*sin(Pi*x)*sin(Pi*x)*cos(Pi*y);

	return List(r, w);
}

Expr resid(const Expr& t) {

	const double Pi = 4.0*atan(1.0);
	Expr x = new CoordExpr(0);
	Expr y = new CoordExpr(1);

	Expr ct = cos(t);
	Expr st = sin(t);
	Expr cx = cos(Pi*x);
	Expr sx = sin(Pi*x);
	Expr cy = cos(Pi*y);
	Expr sy = sin(Pi*y);

	Expr R_r = (cy*exp(st)*(-1 + ct*(1 + cx) + pow(Pi,2) + 
       cy*exp(st)*pow(sx,2) + 
       cx*(-1 + 2*pow(Pi,2) + cy*exp(st)*pow(sx,2))))/2.0;

	Expr R_w = -0.5*(cy*exp(st)*(4*pow(cx,2)*pow(Pi,2) + 
       cx*cy*exp(st)*pow(sx,2) - 
       (2 + 2*ct - cy*exp(st) + 6*pow(Pi,2))*pow(sx,2))
     );

	return List(R_r, R_w);
}

int main(int argc, char** argv)
{
  try
  {
    int nx = 32;
    int nt = 32;
    double tFinal = 1.0;

    Sundance::setOption("nx", nx, "Number of elements");
    Sundance::setOption("nt", nt, "Number of timesteps");
    Sundance::setOption("tFinal", tFinal, "Final time");
    
    Sundance::init(&argc, &argv);

    /* Creation of vector type */
    VectorType<double> vecType = new EpetraVectorType();

    /* Set up mesh */
    MeshType meshType = new BasicSimplicialMeshType();
      
    MeshSource meshSrc = new PartitionedRectangleMesher(
      0.0, 1.0, nx,
      0.0, 1.0, nx,
      meshType);
    Mesh mesh = meshSrc.getMesh();

    /* Specification of cell filters */
    CellFilter interior = new MaximalCellFilter();
		
    /* set up test and unknown functions */
    BasisFamily basis = new Lagrange(1);
    Expr r = new UnknownFunction(basis, "r");
    Expr w = new UnknownFunction(basis, "w");
    Expr rHat = new TestFunction(basis, "rHat");
    Expr wHat = new TestFunction(basis, "wHat");
		Expr U = List(r, w);
		Expr UHat = List(rHat, wHat);

    /* set up differential operators */
    Expr grad = gradient(2);

    Expr t = new Sundance::Parameter(0.0);
    Expr tPrev = new Sundance::Parameter(0.0);


    DiscreteSpace discSpace(mesh, List(basis, basis), vecType);
    Expr uEx = uExact(t);
    L2Projector proj(discSpace, uEx);
    Expr UPrev = proj.project();
		Expr UNewt = copyDiscreteFunction(UPrev, "UNewt");

		Expr rPrev = UPrev[0];
		Expr wPrev = UPrev[1];


    /* Define quadrature rule */
    QuadratureFamily quad4 = new GaussianQuadrature(4);

    double deltaT = tFinal/nt;

    /* Create the weak form */
    Expr eqn = Integral(interior, UHat*(U-UPrev)/deltaT
      + 0.5*(grad*rHat)*(grad*r + grad*rPrev) 
      + 0.5*(grad*wHat)*(grad*w + grad*wPrev) 
			- 0.5*rHat*(r + rPrev - r*w - rPrev*wPrev)
			+ 0.5*wHat*(w + wPrev - r*w - rPrev*wPrev)
			- 0.5*UHat*(resid(t) + resid(tPrev)),
			quad4);

    Expr bc;

    NonlinearProblem prob(mesh, eqn, bc, UHat, U, UNewt, vecType);

		NonlinearSolver<double> solver 
      = NonlinearSolverBuilder::createSolver("playa-newton-amesos.xml");
    

    FieldWriter w0 = new VTKWriter("LotkaVolterra2D-0");
    w0.addMesh(mesh);
    w0.addField("R", new ExprFieldWrapper(UPrev[0]));
    w0.addField("W", new ExprFieldWrapper(UPrev[1]));
    w0.write();

    for (int i=0; i<nt; i++)
    {
      t.setParameterValue((i+1)*deltaT);
      tPrev.setParameterValue(i*deltaT);
      Out::root() << "t=" << (i+1)*deltaT << endl;

      SolverState<double> state = prob.solve(solver);

      TEUCHOS_TEST_FOR_EXCEPTION(state.finalState() != SolveConverged,
        std::runtime_error,
        "Nonlinear solve failed to converge: message=" << state.finalMsg());
          
      updateDiscreteFunction(UNewt, UPrev);

      
      std::ostringstream oss;
      oss << "LotkaVolterra2D-" << i+1;
      FieldWriter w = new VTKWriter(oss.str());
      w.addMesh(mesh);
      w.addField("R", new ExprFieldWrapper(UNewt[0]));
      w.addField("W", new ExprFieldWrapper(UNewt[1]));
      w.write();
    }


    
    double err = L2Norm(mesh, interior, uExact(t)-UPrev, quad4);
    Out::root() << "error norm=" << err << endl;

    double h = 1.0/(nx-1.0);
    double tol = 5.0*pow(h,2.0);
    Out::root() << "tol=" << tol << endl;
    
    
    Sundance::passFailTest(err, tol);
  }
	catch(std::exception& e) 
  {
    Sundance::handleException(e);
  }
  Sundance::finalize(); 
  return Sundance::testStatus();
}

