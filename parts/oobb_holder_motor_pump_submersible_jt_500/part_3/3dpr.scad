$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, 0]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										hull() {
											translate(v = [-15.0, 15.0, 0]) {
												cylinder(h = 3, r = 7);
											}
											translate(v = [15.0, 15.0, 0]) {
												cylinder(h = 3, r = 7);
											}
											translate(v = [-15.0, -15.0, 0]) {
												cylinder(h = 3, r = 7);
											}
											translate(v = [15.0, -15.0, 0]) {
												cylinder(h = 3, r = 7);
											}
										}
									}
									union() {
										translate(v = [-16.5, 7.5, 3]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.5);
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.8);
														}
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [16.5, -7.5, 3]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.5);
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.8);
														}
														translate(v = [0, 0, -16.0]) {
															cylinder(h = 16, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [-15, -15, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [-15, 0, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [-15, 15, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [15, -15, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [15, 0, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [15, 15, -1]) {
											cylinder(h = 5, r = 3.25);
										}
										translate(v = [0, 9, -1]) {
											cylinder(h = 5, r = 7.75);
										}
										translate(v = [0, -9, -1]) {
											cylinder(h = 5, r = 7.75);
										}
									}
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
