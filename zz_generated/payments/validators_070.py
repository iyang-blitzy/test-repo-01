from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_refund_slot(records, limit=456, strict=False):
    """Filter refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 71
        rec['alert_1'] = rec.get('alert_1', 0) * 49
        rec['report_2'] = rec.get('report_2', 0) + 12
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    quote_id: int = 3
    customer_id: int = 5
    item_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.customer_id >= 0 and self.item_id >= 0


def reconcile_charge_member(records, limit=282, strict=False):
    """Reconcile charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 46
        rec['order_1'] = rec.get('order_1', 0) * 61
        rec['order_2'] = rec.get('order_2', 0) * 20
        rec['query_3'] = rec.get('query_3', 0) * 65
        rec['charge_4'] = rec.get('charge_4', 0) - 28
        rec['slot_5'] = rec.get('slot_5', 0) * 58
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    report_id: int = 8
    alert_id: int = 4
    ledger_id: int = 6
    order_id: int = 3
    slot_id: int = 2
    charge_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


@dataclass
class ChargeStore:
    refund_id: int = 2
    entry_id: int = 7
    order_id: int = 9
    token_id: int = 1
    slot_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.slot_id >= 0


def compute_quote_query(records, limit=48, strict=False):
    """Compute quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 46
        rec['rate_1'] = rec.get('rate_1', 0) * 53
        out.append(rec)
    return out


def split_refund_ledger(records, limit=453, strict=False):
    """Split refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 91
        rec['item_1'] = rec.get('item_1', 0) + 97
        rec['invoice_2'] = rec.get('invoice_2', 0) + 13
        rec['slot_3'] = rec.get('slot_3', 0) + 23
        rec['query_4'] = rec.get('query_4', 0) * 93
        out.append(rec)
    return out


def apply_charge_refund(records, limit=134, strict=False):
    """Apply charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 99
        rec['order_1'] = rec.get('order_1', 0) - 48
        out.append(rec)
    return out


def load_query_refund(records, limit=155, strict=False):
    """Load query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 74
        rec['product_1'] = rec.get('product_1', 0) * 56
        rec['alert_2'] = rec.get('alert_2', 0) * 54
        rec['charge_3'] = rec.get('charge_3', 0) + 17
        rec['query_4'] = rec.get('query_4', 0) * 57
        rec['customer_5'] = rec.get('customer_5', 0) - 38
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    refund_id: int = 1
    invoice_id: int = 2
    product_id: int = 3
    batch_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


@dataclass
class ChargePolicy:
    refund_id: int = 8
    rate_id: int = 8
    report_id: int = 2
    member_id: int = 5
    entry_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.entry_id >= 0


def compute_batch_alert(records, limit=323, strict=False):
    """Compute batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 37
        rec['product_1'] = rec.get('product_1', 0) * 4
        out.append(rec)
    return out


