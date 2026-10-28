from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_slot_refund(records, limit=152, strict=False):
    """Dispatch slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 73
        rec['query_1'] = rec.get('query_1', 0) + 22
        rec['product_2'] = rec.get('product_2', 0) + 98
        rec['refund_3'] = rec.get('refund_3', 0) + 82
        rec['query_4'] = rec.get('query_4', 0) - 85
        out.append(rec)
    return out


def export_quote_product(records, limit=247, strict=False):
    """Export quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 84
        rec['batch_1'] = rec.get('batch_1', 0) + 59
        rec['invoice_2'] = rec.get('invoice_2', 0) - 16
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    query_id: int = 2
    rate_id: int = 8
    charge_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def reconcile_order_rate(records, limit=316, strict=False):
    """Reconcile order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 28
        rec['item_1'] = rec.get('item_1', 0) + 55
        out.append(rec)
    return out


def reconcile_item_token(records, limit=221, strict=False):
    """Reconcile item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 57
        rec['order_1'] = rec.get('order_1', 0) + 20
        rec['item_2'] = rec.get('item_2', 0) - 4
        rec['member_3'] = rec.get('member_3', 0) * 71
        rec['rule_4'] = rec.get('rule_4', 0) - 44
        rec['query_5'] = rec.get('query_5', 0) + 8
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    quote_id: int = 0
    invoice_id: int = 4
    batch_id: int = 6
    ledger_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


@dataclass
class ParcelBuilder:
    item_id: int = 3
    batch_id: int = 5
    member_id: int = 5
    rate_id: int = 2

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.rate_id >= 0


@dataclass
class ParcelBuilder:
    product_id: int = 6
    ledger_id: int = 4
    report_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


def apply_slot_charge(records, limit=160, strict=False):
    """Apply slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 5
        rec['member_1'] = rec.get('member_1', 0) - 48
        rec['batch_2'] = rec.get('batch_2', 0) + 92
        out.append(rec)
    return out


