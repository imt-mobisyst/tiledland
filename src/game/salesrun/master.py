import random, hacka, tiledland as tild

from .seller import Seller
from .town import Town

class GameEngine( hacka.AbsGame ) :

    # Initialization:
    def __init__( self, town, numberOfPlayers=1, numberOfSellers= 1, tic= 10, seed=False ):
        super().__init__()
        self._seed= seed
        # GameEngine:
        assert( type(town) == Town )
        self._numberOfPlayers= numberOfPlayers
        self._model= town
        self._model.clearUnits()
        self._model.computeDistances()
        self._initialTic= tic
        self._tic= 0
        # Initialize Players:
        for pId in range(1, self._numberOfPlayers+1) :
            for tileId in random.choices( range(1, self._model.size()+1 ), k = numberOfSellers ) :
                self._model.tileAppendUnit( tileId, Seller(owner=pId) )
        self._scores= [ 0.0 for i in range(self._numberOfPlayers+1) ]
    
    # Game interface :
    def init(self):
        self._msg= [ hacka.DataTree("Hello player", [i]) for i in range(self._nbPlayer+1) ]
        self._tic= 0
        return hacka.DataTree("EchoGame", [self._nbPlayer, self._nbTics])
    
    def playerHand( self, iPlayer=1 ):
        # Engine :
        data= hacka.DataTree( "State", [self._tic], self._scores )
        # Missions :
        data.append( self._model.missionsAsDataTree() )
        # Sellers :
        data.append( self._model.sellersAsDataTree() )
        return data

    def applyAction( self, action, iPlayer=1 ):
        # Interpret action string
        decompo= action.split(" ")
        iSeller= 1
        while len(decompo) > 0 and iSeller <= self.numberOfPlayers() :
            act= decompo.pop(0)
            if act == 'go' :
                clockDir= int(decompo.pop(0))
                self.setMoveAction(iPlayer, iSeller, clockDir)
            elif act == 'do' :
                missionId= int(decompo.pop(0))
                self.setMissionAction(iPlayer, iSeller, missionId)
            elif act != 'pass' :
                break
            iSeller+=1
        return True

    def tic( self ):
        self.applyMoveActions()

    def isEnded( self ):
        # if the counter reach it final value
        return self.ticCounter() == 0

    def playerScore( self, iPlayer=1 ):
        # All players are winners.
        return self.score(iPlayer)

    def numberOfPlayers(self):
        return self._numberOfPlayers

    # Accessor :
    def town(self):
        return self._model
    
    def score(self, iPlayer):
        return self._scores[iPlayer]
    
    def numberOfSellers(self, iPlayer=1):
        return len( self._model.units(iPlayer) )
    
    def ticCounter(self):
        return self._tic

    # Game interface :
    def init(self, mission=None):
        self._tic= self._initialTic
        self._scores= [ 0.0 for i in range( self.numberOfPlayers()+1 ) ]
        self._model.clearMissions()
        if mission is None :
            self._model.addMissionAtRandom()
        else :
            self._model.addMission( mission[0], mission[1] )
        return self._model.asDataTree()

    def setMoveAction( self, iPlayer, iSeller, clockDir ):
        # Security:
        if not(self._model.isUnit(iSeller, iPlayer) and 0 <= clockDir and clockDir <= 12):
            return False
        self._model.unit(iSeller, iPlayer).setMove(clockDir)
        return True
    
    def setMissionAction(self, iPlayer, iSeller, iMission):
        # Security:
        model= self._model
        if not( model.isUnit(iPlayer, iSeller) and model.isMission(iMission) ) :
            return False
        # Localvariable:
        seller= model.unit(iSeller, iPlayer)
        iFrom, iTo, pay, owner= model.mission(iMission).asTuple()
        # Mission start:
        if seller.mission() == 0 :
            if seller.tile() == iFrom and owner == 0 :
                seller.setMission( iMission )
                model.updateMission(iMission, iFrom, iTo, pay, iPlayer)
                return True
            return False
        # Mission end:
        if seller.mission() == iMission and seller.tile() == iTo :
            seller.setMission(0)
            self._scores[iPlayer]+= pay
            model.updateMission(iMission, 0, iTo, 0, iPlayer)
            model.addMissionAtRandom()
            return True
        return False

    def applyMoveActions(self):
        collision= 0
        # Visit all units:
        for iPlayer in range( 1, self._numberOfPlayers+1 ):
            for mobile in self._model.units(iPlayer) :
                if mobile.move() != 0 :
                    self._model.move( mobile.tile(), mobile.move() )
                    self._scores[iPlayer]+= -1
        # Clean moves:
        self._model.initMoves()
        self._tic-= 1
        return collision
    
    def applyMoveActionsWithCollide(self):
        collision= 0
        reserved= []
        blocked= []
        # Get players moves:
        moves= [[]]
        for iPlayer in range( 1, self._numberOfPlayers+1 ):
            moves.append([])
            for mobile in self._model.units(iPlayer) :
                iFrom= mobile.tile()
                iTo= self._model.clockposition( iFrom, mobile.move() )
                moves[iPlayer].append( [iFrom, iTo] )
        
        # Start Collision: 
        for iPlayer in range( 1, self._numberOfPlayers+1 ):
            for m in moves[iPlayer] :
                if m[0] != m[1] and self._model.tile(m[1]).count() > 0 :
                    self._scores[iPlayer]+= -100
                    collision+= 1
                    m[1]= m[0]

        # Reserve and block:
        for iPlayer in range( 1, self._numberOfPlayers+1 ):
            for m in moves[iPlayer] :
                if m[0] != m[1] :
                    if m[1] in reserved :
                        if m[1] not in blocked :
                            blocked.append(m[1])
                    else:
                        reserved.append(m[1])

        # Apply non-bloked moves :
        for iPlayer in range( 1, self._numberOfPlayers+1 ):
            for m in moves[iPlayer] :
                if m[1] in blocked :
                    self._scores[iPlayer]+= -100
                    collision+= 1
                else:
                    self._model.teleport( m[0], m[1] )
        
        # Clean moves:
        self._model.initMoves()
        self._tic-= 1
        return collision
   
    
    def toward(self, iTile, iTarget):
        town= self.town()
        # If no need to move:
        if iTile == iTarget :
            return 0, iTile
        # Get candidates:
        clockdirs= town.clockBearing(iTile)
        nextTiles= town.adjacencies(iTile)
        selectedDir= clockdirs[0]
        selectedNext= nextTiles[0]
        # Test all candidates:
        for clock, tile in zip( clockdirs, nextTiles ) :
            if town._distances[tile][iTarget] < town._distances[selectedNext][iTarget] :
                selectedDir= clock
                selectedNext= tile
        # Return the selected candidates:
        return selectedDir, selectedNext

    def path(self, iTile, iTarget):
        clock, tile= self.toward(iTile, iTarget)
        move= [clock]
        path= [tile]
        while tile != iTarget :
            clock, tile= self.toward(tile, iTarget)
            move.append( clock )
            path.append( tile )
        return move, path
    
class GameMaster( hacka.SequentialGameMaster ) :
    def __init__( self, town, numberOfPlayers=1, numberOfSellers= 1, tic= 10, seed=False ):
        super().__init__(
            GameEngine( town, numberOfPlayers, numberOfSellers, tic, seed ),
            numberOfPlayers
    )
